import numpy as np
from scipy.optimize import brentq

def survival_probability(
    time: float,
    hazard_rate: float,
) -> float:
    """Survival probability under a constant hazard rate."""
    return np.exp(-hazard_rate * time)


def default_probability(
    time: float,
    hazard_rate: float,
) -> float:
    """Cumulative probability of default by a given time."""
    return 1.0 - survival_probability(time, hazard_rate)

def interval_default_probability(
    start_time: float,
    end_time: float,
    hazard_rate: float,
) -> float:
    """Probability of default between two times."""
    return (
        survival_probability(start_time, hazard_rate)
        - survival_probability(end_time, hazard_rate)
    )


def discount_factor(
    time: float,
    risk_free_rate: float,
) -> float:
    """Discount factor under a constant continuously compounded rate."""
    return np.exp(-risk_free_rate * time)

def premium_leg_pv(
    spread: float,
    maturity: float,
    hazard_rate: float,
    risk_free_rate: float,
    payment_frequency: int = 4,
) -> float:
    """Present value of the CDS premium leg."""
    dt = 1.0 / payment_frequency
    payment_times = np.arange(dt, maturity + dt, dt)

    pv = 0.0

    for t in payment_times:
        survival = survival_probability(t, hazard_rate)
        discount = discount_factor(t, risk_free_rate)

        pv += spread * dt * discount * survival

    return pv


def protection_leg_pv(
    maturity: float,
    hazard_rate: float,
    risk_free_rate: float,
    recovery_rate: float,
    payment_frequency: int = 4,
) -> float:
    """Present value of the CDS protection leg."""
    dt = 1.0 / payment_frequency
    payment_times = np.arange(dt, maturity + dt, dt)

    pv = 0.0

    for t in payment_times:
        default_prob = interval_default_probability(
            t - dt,
            t,
            hazard_rate,
        )

        discount = discount_factor(t, risk_free_rate)

        pv += (
            (1.0 - recovery_rate)
            * discount
            * default_prob
        )

    return pv





def calibrate_hazard_rate(
    spread: float,
    maturity: float,
    risk_free_rate: float,
    recovery_rate: float,
    payment_frequency: int = 4,
) -> float:
    """Calibrate the constant hazard rate to a CDS spread."""

    def pricing_error(hazard_rate: float) -> float:
        premium = premium_leg_pv(
            spread,
            maturity,
            hazard_rate,
            risk_free_rate,
            payment_frequency,
        )

        protection = protection_leg_pv(
            maturity,
            hazard_rate,
            risk_free_rate,
            recovery_rate,
            payment_frequency,
        )

        return protection - premium

    return brentq(pricing_error, 1e-8, 1.0)




def cds_value(
    contractual_spread: float,
    maturity: float,
    hazard_rate: float,
    risk_free_rate: float,
    recovery_rate: float,
    payment_frequency: int = 4,
) -> float:
    """Value of a CDS to the protection buyer."""

    premium = premium_leg_pv(
        contractual_spread,
        maturity,
        hazard_rate,
        risk_free_rate,
        payment_frequency,
    )

    protection = protection_leg_pv(
        maturity,
        hazard_rate,
        risk_free_rate,
        recovery_rate,
        payment_frequency,
    )

    return protection - premium