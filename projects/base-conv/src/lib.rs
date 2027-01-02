//! Converts integers between numeric bases (radix 2 to 36).
//!
//! The core function [`convert`] parses `value` as a number written in base
//! `from`, then renders the same number in base `to`. Digits above 9 in the
//! output are lowercase (`a`..`z`), matching `std`'s `to_str` /
//! `from_str_radix` convention.

use std::num::IntErrorKind;

/// What went wrong when converting a number between bases.
#[derive(Debug, Clone, PartialEq, Eq)]
pub enum Error {
    /// A base outside the supported `2..=36` range was requested.
    InvalidBase(u32),
    /// The input was empty (or contained only whitespace).
    Empty,
    /// The input contains a character that is not a valid digit for its base.
    InvalidDigit,
    /// The input number is too large to be represented.
    Overflow,
}

impl std::fmt::Display for Error {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        match self {
            Error::InvalidBase(base) => write!(
                f,
                "base {base} is not supported; bases must be between 2 and 36"
            ),
            Error::Empty => write!(f, "the number to convert is empty"),
            Error::InvalidDigit => {
                write!(f, "the input has a digit that is not valid for its base")
            }
            Error::Overflow => write!(f, "the input number is too large to convert"),
        }
    }
}

impl std::error::Error for Error {}

/// Converts `value`, written in base `from`, into a string in base `to`.
///
/// * `from` and `to` must both be in `2..=36`.
/// * `value` may carry a leading `+` or `-` sign.
/// * Surrounding whitespace around `value` is ignored.
/// * Digits above 9 in the output are lowercase.
pub fn convert(value: &str, from: u32, to: u32) -> Result<String, Error> {
    if !(2..=36).contains(&from) {
        return Err(Error::InvalidBase(from));
    }
    if !(2..=36).contains(&to) {
        return Err(Error::InvalidBase(to));
    }

    let trimmed = value.trim();
    if trimmed.is_empty() {
        return Err(Error::Empty);
    }

    let number = i128::from_str_radix(trimmed, from).map_err(|err| match *err.kind() {
        IntErrorKind::Empty => Error::Empty,
        IntErrorKind::InvalidDigit => Error::InvalidDigit,
        IntErrorKind::PosOverflow | IntErrorKind::NegOverflow => Error::Overflow,
        // Any other parse failure is, from the caller's point of view, a bad digit.
        _ => Error::InvalidDigit,
    })?;

    Ok(to_radix(number, to))
}

/// Renders `number` in base `radix` (which must be in `2..=36`), using
/// lowercase letters for digits above 9.
fn to_radix(number: i128, radix: u32) -> String {
    debug_assert!((2..=36).contains(&radix));

    if number == 0 {
        return String::from("0");
    }

    const DIGITS: &[u8] = b"0123456789abcdefghijklmnopqrstuvwxyz";

    // Work on the unsigned magnitude so that negating i128::MIN cannot overflow.
    let negative = number < 0;
    let mut magnitude = number.unsigned_abs();

    let mut digits: Vec<char> = Vec::new();
    while magnitude > 0 {
        let digit = (magnitude % u128::from(radix)) as usize;
        digits.push(DIGITS[digit] as char);
        magnitude /= u128::from(radix);
    }

    let mut result: String = digits.into_iter().rev().collect();
    if negative {
        result.insert(0, '-');
    }
    result
}