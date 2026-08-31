import sys
from pathlib import Path


project_root = Path(__file__).resolve().parents[1]
sys.path.append(str(project_root))

from src.cds import (
    survival_probability,
    default_probability,
    interval_default_probability,
    premium_leg_pv,
    protection_leg_pv,
    calibrate_hazard_rate,
    cds_value,
)

project_root = Path(__file__).resolve().parents[1]
sys.path.append(str(project_root))

from src.cds import (
    survival_probability,
    default_probability,
)

def test_survival_and_default_probabilities_sum_to_one():
    hazard_rate = 0.02
    maturity = 5.0

    survival = survival_probability(
        maturity,
        hazard_rate,
    )

    default = default_probability(
        maturity,
        hazard_rate,
    )

    assert abs(survival + default - 1.0) < 1e-12


def test_interval_default_probabilities_sum_to_cumulative_default_probability():
    hazard_rate = 0.02
    maturity = 5.0
    interval = 0.25

    payment_times = [
        interval * i
        for i in range(1, int(maturity / interval) + 1)
    ]

    interval_defaults = [
        interval_default_probability(
            t - interval,
            t,
            hazard_rate,
        )
        for t in payment_times
    ]

    cumulative_default = default_probability(
        maturity,
        hazard_rate,
    )

    assert abs(sum(interval_defaults) - cumulative_default) < 1e-12

def test_calibrated_hazard_rate_reprices_par_cds():
    spread = 0.012
    maturity = 5.0
    risk_free_rate = 0.03
    recovery_rate = 0.40

    hazard_rate = calibrate_hazard_rate(
        spread,
        maturity,
        risk_free_rate,
        recovery_rate,
    )

    premium = premium_leg_pv(
        spread,
        maturity,
        hazard_rate,
        risk_free_rate,
    )

    protection = protection_leg_pv(
        maturity,
        hazard_rate,
        risk_free_rate,
        recovery_rate,
    )

    assert abs(protection - premium) < 1e-10


def test_off_market_cds_has_positive_value_after_spread_widening():
    contractual_spread = 0.012
    market_spread = 0.020
    maturity = 5.0
    risk_free_rate = 0.03
    recovery_rate = 0.40

    market_hazard_rate = calibrate_hazard_rate(
        market_spread,
        maturity,
        risk_free_rate,
        recovery_rate,
    )

    value = cds_value(
        contractual_spread,
        maturity,
        market_hazard_rate,
        risk_free_rate,
        recovery_rate,
    )

    assert value > 0.0