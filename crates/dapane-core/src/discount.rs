//! Exact rational annual cash-flow discounting under real discount rates.
//!
//! All arithmetic uses bounded arbitrary-precision rational numbers matching
//! `dapane-core`'s unsigned numeric contract. Rounding is half-even per period
//! and independently half-even on the exact summed present value.

use num_rational::BigRational;
use num_traits::{One, Zero};
use serde::{Deserialize, Serialize};

use crate::{DapaneError, ExactNumber, Rational, json, numeric};

pub const DISCOUNT_SCHEMA_VERSION: &str = "0.1";
pub const DISCOUNT_METHOD_VERSION: &str = "dapane-discount-v0.1.0";
const MAX_HORIZON_YEARS: usize = 256;

/// Within-period cash-flow timing convention.
#[derive(Debug, Clone, Copy, Serialize, Deserialize, PartialEq, Eq)]
#[serde(rename_all = "snake_case")]
pub enum DiscountTiming {
    StartOfYear,
    EndOfYear,
}

fn default_scale() -> u8 {
    2
}

/// Strictly versioned annual real cash-flow discounting request.
#[derive(Debug, Clone, Serialize, Deserialize, PartialEq, Eq)]
#[serde(deny_unknown_fields)]
pub struct DiscountRequest {
    pub schema_version: String,
    pub basis: String,
    pub real_rate: ExactNumber,
    pub timing: DiscountTiming,
    #[serde(default = "default_scale")]
    pub scale: u8,
    pub annual_amounts: Vec<ExactNumber>,
}

/// Per-period exact and rounded present value.
#[derive(Debug, Clone, Serialize, Deserialize, PartialEq, Eq)]
#[serde(deny_unknown_fields)]
pub struct DiscountPeriodReport {
    pub year_index: usize,
    pub exponent: u32,
    pub undiscounted_exact: Rational,
    pub present_value_exact: Rational,
    pub present_value_rounded: String,
}

/// Deterministic discounting report with exact rational conservation.
#[derive(Debug, Clone, Serialize, Deserialize, PartialEq, Eq)]
#[serde(deny_unknown_fields)]
pub struct DiscountReport {
    pub schema_version: String,
    pub method_version: String,
    pub basis: String,
    pub real_rate: Rational,
    pub timing: DiscountTiming,
    pub scale: u8,
    pub horizon_years: usize,
    pub present_value_exact: Rational,
    pub present_value_rounded: String,
    pub periods: Vec<DiscountPeriodReport>,
}

fn failure(code: &str, message: &str, path: &str) -> DapaneError {
    DapaneError::new(code, message, path)
}

/// Parse a strict JSON discount request and return a canonical JSON report.
pub fn evaluate_discount_json(input: &str) -> Result<String, DapaneError> {
    let value = json::parse_value(input)?;
    let request: DiscountRequest = serde_json::from_value(value)
        .map_err(|error| failure("invalid_request", &error.to_string(), "/"))?;
    json::canonical(&json::value(&evaluate_discount(&request)?)?)
}

/// Compute exact-rational present values under a real annual discount rate.
///
/// The function is pure: it uses no clock, network access, or random state.
/// Any validation or precision-bound failure returns no partial report.
pub fn evaluate_discount(request: &DiscountRequest) -> Result<DiscountReport, DapaneError> {
    json::check_typed_size(request)?;
    if request.schema_version != DISCOUNT_SCHEMA_VERSION {
        return Err(failure(
            "unsupported_schema",
            "Supported discount schema_version is 0.1",
            "/schema_version",
        ));
    }
    if request.basis != "real" {
        return Err(failure(
            "basis_mismatch",
            "Real discount rate cannot be applied to non-real cash flows",
            "/basis",
        ));
    }
    if usize::from(request.scale) > numeric::MAX_DECIMAL_SCALE {
        return Err(failure(
            "precision_limit",
            "Rounding scale exceeds maximum supported scale 36",
            "/scale",
        ));
    }
    if request.annual_amounts.is_empty() {
        return Err(failure(
            "invalid_request",
            "annual_amounts must contain at least one period",
            "/annual_amounts",
        ));
    }
    if request.annual_amounts.len() > MAX_HORIZON_YEARS {
        return Err(failure(
            "input_limit",
            "annual_amounts exceeds maximum horizon of 256 years",
            "/annual_amounts",
        ));
    }

    let rate = numeric::parse(&request.real_rate, "/real_rate")?;
    let max_rate = BigRational::new(1.into(), 2.into());
    if rate > max_rate {
        return Err(failure(
            "invalid_rate",
            "real_rate exceeds the 0.5 (50%) upper bound",
            "/real_rate",
        ));
    }
    let one_plus_rate = numeric::bounded(BigRational::one() + &rate, "/real_rate")?;

    let mut pv_total = BigRational::zero();
    let mut factor = match request.timing {
        DiscountTiming::StartOfYear => BigRational::one(),
        DiscountTiming::EndOfYear => one_plus_rate.clone(),
    };
    let mut periods = Vec::with_capacity(request.annual_amounts.len());

    for (idx, raw_amount) in request.annual_amounts.iter().enumerate() {
        let path = format!("/annual_amounts/{idx}");
        let amount = numeric::parse(raw_amount, &path)?;
        let exponent = match request.timing {
            DiscountTiming::StartOfYear => idx as u32,
            DiscountTiming::EndOfYear => (idx + 1) as u32,
        };
        let pv = numeric::bounded(&amount / &factor, &path)?;
        pv_total = numeric::bounded(pv_total + &pv, &path)?;

        let minor = numeric::rounded_minor(&pv, request.scale);
        periods.push(DiscountPeriodReport {
            year_index: idx,
            exponent,
            undiscounted_exact: numeric::wire(&amount),
            present_value_exact: numeric::wire(&pv),
            present_value_rounded: numeric::format_minor(&minor, request.scale),
        });

        if idx + 1 < request.annual_amounts.len() {
            factor = numeric::bounded(&factor * &one_plus_rate, &path)?;
        }
    }

    let total_minor = numeric::rounded_minor(&pv_total, request.scale);
    Ok(DiscountReport {
        schema_version: DISCOUNT_SCHEMA_VERSION.to_owned(),
        method_version: DISCOUNT_METHOD_VERSION.to_owned(),
        basis: request.basis.clone(),
        real_rate: numeric::wire(&rate),
        timing: request.timing,
        scale: request.scale,
        horizon_years: request.annual_amounts.len(),
        present_value_exact: numeric::wire(&pv_total),
        present_value_rounded: numeric::format_minor(&total_minor, request.scale),
        periods,
    })
}

#[cfg(test)]
mod tests {
    use super::*;

    fn req(amounts: &[&str], rate: &str, timing: DiscountTiming) -> DiscountRequest {
        DiscountRequest {
            schema_version: "0.1".to_owned(),
            basis: "real".to_owned(),
            real_rate: ExactNumber::Decimal(rate.to_owned()),
            timing,
            scale: 2,
            annual_amounts: amounts
                .iter()
                .map(|s| ExactNumber::Decimal((*s).to_owned()))
                .collect(),
        }
    }

    #[test]
    fn pbac_5_percent_start_of_year_exact() {
        // 100 + 105 / 1.05 + 110.25 / 1.05^2 = 300
        let report = evaluate_discount(&req(
            &["100", "105", "110.25"],
            "0.05",
            DiscountTiming::StartOfYear,
        ))
        .unwrap();
        assert_eq!(report.method_version, DISCOUNT_METHOD_VERSION);
        assert_eq!(report.horizon_years, 3);
        assert_eq!(report.present_value_exact.numerator, "300");
        assert_eq!(report.present_value_exact.denominator, "1");
        assert_eq!(report.present_value_rounded, "300.00");
        assert_eq!(report.periods[0].exponent, 0);
        assert_eq!(report.periods[2].exponent, 2);
    }

    #[test]
    fn qld_paf_7_percent_end_of_year_exact() {
        // 107 / 1.07 + 114.49 / 1.07^2 = 200
        let report =
            evaluate_discount(&req(&["107", "114.49"], "0.07", DiscountTiming::EndOfYear)).unwrap();
        assert_eq!(report.present_value_exact.numerator, "200");
        assert_eq!(report.present_value_exact.denominator, "1");
        assert_eq!(report.present_value_rounded, "200.00");
        assert_eq!(report.periods[0].exponent, 1);
        assert_eq!(report.periods[1].exponent, 2);
    }

    #[test]
    fn zero_rate_preserves_sum() {
        let report = evaluate_discount(&req(
            &["10.00", "20.50", "0.50"],
            "0",
            DiscountTiming::StartOfYear,
        ))
        .unwrap();
        assert_eq!(report.present_value_rounded, "31.00");
        assert_eq!(report.real_rate.numerator, "0");
    }

    #[test]
    fn rejects_nominal_basis_high_rate_and_empty_amounts() {
        let mut nominal = req(&["100"], "0.05", DiscountTiming::StartOfYear);
        nominal.basis = "nominal".to_owned();
        assert_eq!(
            evaluate_discount(&nominal).unwrap_err().code,
            "basis_mismatch"
        );

        let high = req(&["100"], "0.51", DiscountTiming::StartOfYear);
        assert_eq!(evaluate_discount(&high).unwrap_err().code, "invalid_rate");

        let empty = req(&[], "0.05", DiscountTiming::StartOfYear);
        assert_eq!(
            evaluate_discount(&empty).unwrap_err().code,
            "invalid_request"
        );
    }

    #[test]
    fn json_rejects_duplicates_and_unknown_fields() {
        let dup = r#"{"schema_version":"0.1","basis":"real","basis":"real","real_rate":"0.05","timing":"start_of_year","annual_amounts":["100"]}"#;
        assert_eq!(
            evaluate_discount_json(dup).unwrap_err().code,
            "invalid_json"
        );

        let unknown = r#"{"schema_version":"0.1","basis":"real","real_rate":"0.05","timing":"start_of_year","annual_amounts":["100"],"extra":1}"#;
        assert_eq!(
            evaluate_discount_json(unknown).unwrap_err().code,
            "invalid_request"
        );
    }
}
