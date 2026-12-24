"""Stock reorder calculator. Quantities are whole units."""
import math


def units_needed(daily_demand: float, days: int) -> int:
    """Units needed to cover `days` of demand; a partial unit always rounds up."""
    return math.ceil(daily_demand * days)


DEFAULT_SAFETY_DAYS = 2


def reorder_quantity(daily_demand: float, lead_time_days: int, on_hand: int, safety_days: int = DEFAULT_SAFETY_DAYS) -> int:
    return max(units_needed(daily_demand, lead_time_days + safety_days) - on_hand, 0)


def reorder_report(sku: str, daily_demand: float, lead_time_days: int, on_hand: int) -> dict:
    return {
        "sku": sku,
        "lead_time_units": units_needed(daily_demand, lead_time_days),
        "on_hand": on_hand,
        "reorder": reorder_quantity(daily_demand, lead_time_days, on_hand),
    }


def format_units(n: int) -> str:
    return f"{n} unit" if n == 1 else f"{n} units"
