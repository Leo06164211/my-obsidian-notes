"""最小可运行的供应链MVP核心逻辑。"""

from dataclasses import dataclass


@dataclass
class ReplenishmentInput:
    avg_daily_sales: float
    coverage_days: int
    safety_days: int
    available_stock: int
    in_transit_stock: int
    moq: int = 1
    box_qty: int = 1


def calculate_replenishment(inp: ReplenishmentInput) -> dict:
    """按照基础公式计算建议补货数量（件/箱）。"""
    demand_qty = inp.avg_daily_sales * inp.coverage_days
    safety_qty = inp.avg_daily_sales * inp.safety_days
    raw_qty = max(0, round(demand_qty + safety_qty - inp.available_stock - inp.in_transit_stock))

    if inp.moq > 1 and raw_qty > 0:
        raw_qty = ((raw_qty + inp.moq - 1) // inp.moq) * inp.moq

    if inp.box_qty > 1 and raw_qty > 0:
        raw_qty = ((raw_qty + inp.box_qty - 1) // inp.box_qty) * inp.box_qty

    return {
        "demand_qty": round(demand_qty, 2),
        "safety_qty": round(safety_qty, 2),
        "suggested_qty": int(raw_qty),
        "suggested_boxes": int(raw_qty // inp.box_qty) if inp.box_qty else 0,
    }


@dataclass
class LogisticsInput:
    actual_weight_kg: float
    volume_weight_kg: float
    first_weight_kg: float
    first_price: float
    continued_weight_kg: float
    continued_price: float
    op_fee: float = 0.0
    min_charge: float = 0.0
    carton_qty: int = 1
    unit_qty: int = 1


def estimate_logistics_cost(inp: LogisticsInput) -> dict:
    """计算单票/单箱/单件成本，适用于TC/B仓（规则参数化）。"""
    chargeable_weight = max(inp.actual_weight_kg, inp.volume_weight_kg)
    if chargeable_weight <= inp.first_weight_kg:
        freight = inp.first_price
    else:
        extra_weight = chargeable_weight - inp.first_weight_kg
        extra_steps = int((extra_weight + inp.continued_weight_kg - 1e-9) // inp.continued_weight_kg)
        freight = inp.first_price + extra_steps * inp.continued_price

    total_cost = max(inp.min_charge, freight + inp.op_fee)

    return {
        "chargeable_weight": round(chargeable_weight, 2),
        "total_cost": round(total_cost, 2),
        "cost_per_carton": round(total_cost / max(inp.carton_qty, 1), 2),
        "cost_per_unit": round(total_cost / max(inp.unit_qty, 1), 4),
    }
