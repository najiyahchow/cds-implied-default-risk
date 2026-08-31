# CDS Pricing and Implied Default Risk

This project develops a reduced-form credit-risk framework for pricing credit
default swaps (CDS) and investigating the relationship between observed credit
spreads, recovery assumptions, hazard rates, and implied default probabilities.

The central question is how strongly model-implied default risk depends on the
assumed recovery rate, given that observed spreads do not separately identify
default intensity and loss given default.

## Project overview

A constant-hazard-rate CDS model is implemented from first principles. The
premium and protection legs are valued separately, and the hazard rate is
calibrated so that the two legs have equal present value for a par CDS.

The calibrated model is then used to examine:

- survival and cumulative default probabilities;
- calibration of hazard rates to observed CDS spreads;
- sensitivity of implied default probabilities to recovery-rate assumptions;
- valuation of an off-market CDS under alternative recovery assumptions; and
- the effect of credit-spread stress on model-implied default risk.

The analysis shows that materially different combinations of hazard rate and
recovery can reproduce the same CDS spread. Consequently, implied default
probabilities can vary substantially with the recovery assumption even when
the observed market spread is held fixed.

## Market data

To provide real-market context, the project uses Moody's Aaa and Baa corporate
bond yield spreads from FRED. These series are analysed as indicators of
broader corporate credit conditions, including the Baa–Aaa spread differential
and periods of elevated credit stress.

Corporate bond yield spreads are not treated as CDS quotes. Instead, selected
spread levels are used as stress scenarios for the CDS model to examine how
wider credit spreads translate into higher calibrated hazard rates and implied
default probabilities.

## Repository structure

- `notebooks/01_cds_pricing_basics.ipynb` — CDS valuation, hazard-rate
  calibration, recovery sensitivity, and off-market CDS valuation.
- `notebooks/02_market_credit_spread.ipynb` — analysis of historical corporate
  credit spreads and model-based credit-stress scenarios.
- `src/cds.py` — reusable CDS pricing and calibration functions.
- `tests/` — tests for the core pricing and calibration functions.

## Methodology

Under a constant hazard rate $\lambda$, survival probability is modelled as

$$
S(t)=e^{-\lambda t}.
$$

CDS valuation is based on the present values of the premium and protection
legs. For a par CDS, the hazard rate is calibrated by solving

$$
PV_{\mathrm{premium}} = PV_{\mathrm{protection}}.
$$

The framework is intentionally simplified to isolate the relationship between
credit spreads, hazard rates, recovery assumptions, and implied default risk.
It does not attempt to reproduce the full contractual conventions or term
structure modelling used in production CDS pricing systems.