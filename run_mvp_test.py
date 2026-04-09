"""一键执行 MVP 测试并输出建议的手工验收示例。"""

import sys
import unittest

from mvp_supply_chain import (
    LogisticsInput,
    ReplenishmentInput,
    calculate_replenishment,
    estimate_logistics_cost,
)


def run_unit_tests() -> bool:
    suite = unittest.defaultTestLoader.loadTestsFromName("test_mvp_supply_chain")
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return result.wasSuccessful()


def print_manual_examples() -> None:
    print("\n--- 手工验收示例（便于业务确认）---")

    replenishment_demo = calculate_replenishment(
        ReplenishmentInput(
            avg_daily_sales=12,
            coverage_days=14,
            safety_days=7,
            available_stock=80,
            in_transit_stock=20,
            moq=24,
            box_qty=12,
        )
    )
    print(f"补货测算示例: {replenishment_demo}")

    logistics_demo = estimate_logistics_cost(
        LogisticsInput(
            actual_weight_kg=35,
            volume_weight_kg=31,
            first_weight_kg=20,
            first_price=100,
            continued_weight_kg=5,
            continued_price=15,
            op_fee=10,
            min_charge=120,
            carton_qty=12,
            unit_qty=240,
        )
    )
    print(f"物流费用示例: {logistics_demo}")


def main() -> int:
    success = run_unit_tests()
    print_manual_examples()

    if success:
        print("\n✅ MVP 自动化测试全部通过")
        return 0

    print("\n❌ MVP 自动化测试未通过")
    return 1


if __name__ == "__main__":
    sys.exit(main())
