import unittest

from mvp_supply_chain import (
    LogisticsInput,
    ReplenishmentInput,
    calculate_replenishment,
    estimate_logistics_cost,
)


class TestMvpSupplyChain(unittest.TestCase):
    def test_replenishment_round_up_by_moq_and_box(self):
        result = calculate_replenishment(
            ReplenishmentInput(
                avg_daily_sales=10,
                coverage_days=14,
                safety_days=7,
                available_stock=100,
                in_transit_stock=20,
                moq=24,
                box_qty=12,
            )
        )
        self.assertEqual(result["demand_qty"], 140)
        self.assertEqual(result["safety_qty"], 70)
        self.assertEqual(result["suggested_qty"], 96)
        self.assertEqual(result["suggested_boxes"], 8)

    def test_replenishment_zero_when_stock_is_enough(self):
        result = calculate_replenishment(
            ReplenishmentInput(
                avg_daily_sales=3,
                coverage_days=7,
                safety_days=7,
                available_stock=80,
                in_transit_stock=30,
            )
        )
        self.assertEqual(result["suggested_qty"], 0)

    def test_logistics_cost_estimation(self):
        result = estimate_logistics_cost(
            LogisticsInput(
                actual_weight_kg=32,
                volume_weight_kg=28,
                first_weight_kg=20,
                first_price=100,
                continued_weight_kg=5,
                continued_price=15,
                op_fee=10,
                min_charge=120,
                carton_qty=10,
                unit_qty=200,
            )
        )
        self.assertEqual(result["chargeable_weight"], 32)
        self.assertEqual(result["total_cost"], 155)
        self.assertEqual(result["cost_per_carton"], 15.5)
        self.assertEqual(result["cost_per_unit"], 0.775)


if __name__ == "__main__":
    unittest.main()
