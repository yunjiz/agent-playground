use base_conv::{convert, Error};

// --- Happy path -------------------------------------------------------------

#[test]
fn converts_decimal_to_hex() {
    assert_eq!(convert("255", 10, 16).unwrap(), "ff");
}

#[test]
fn converts_hex_to_decimal_in_any_case() {
    assert_eq!(convert("FF", 16, 10).unwrap(), "255");
    assert_eq!(convert("ff", 16, 10).unwrap(), "255");
}

#[test]
fn converting_to_the_same_base_is_identity() {
    assert_eq!(convert("123", 10, 10).unwrap(), "123");
    assert_eq!(convert("101", 2, 2).unwrap(), "101");
}

#[test]
fn converts_binary_to_decimal() {
    assert_eq!(convert("101", 2, 10).unwrap(), "5");
    assert_eq!(convert("0", 2, 10).unwrap(), "0");
}

#[test]
fn converts_octal_to_decimal() {
    assert_eq!(convert("777", 8, 10).unwrap(), "511");
}

#[test]
fn renders_base36_in_lowercase() {
    assert_eq!(convert("zz", 36, 10).unwrap(), "1295");
    assert_eq!(convert("z", 36, 10).unwrap(), "35");
    // "35" in base 36 is 113 decimal, which is 0x71 in hex.
    assert_eq!(convert("35", 36, 16).unwrap(), "71");
}

// --- Signs and whitespace ---------------------------------------------------

#[test]
fn handles_negative_numbers() {
    assert_eq!(convert("-255", 10, 16).unwrap(), "-ff");
    assert_eq!(convert("-ff", 16, 10).unwrap(), "-255");
    assert_eq!(convert("-zz", 36, 10).unwrap(), "-1295");
}

#[test]
fn accepts_a_leading_plus() {
    assert_eq!(convert("+255", 10, 16).unwrap(), "ff");
}

#[test]
fn trims_surrounding_whitespace() {
    assert_eq!(convert("  255  ", 10, 16).unwrap(), "ff");
}

// --- Bad input: the mistakes and edge cases ---------------------------------

#[test]
fn rejects_a_digit_invalid_for_the_source_base() {
    // '2' is not a valid digit in base 2.
    assert_eq!(convert("12", 2, 10), Err(Error::InvalidDigit));
    // 'g' is not a valid digit in base 16.
    assert_eq!(convert("fg", 16, 10), Err(Error::InvalidDigit));
    assert_eq!(convert("hello", 10, 16), Err(Error::InvalidDigit));
}

#[test]
fn rejects_bases_outside_2_to_36() {
    assert_eq!(convert("255", 10, 1), Err(Error::InvalidBase(1)));
    assert_eq!(convert("255", 10, 37), Err(Error::InvalidBase(37)));
    assert_eq!(convert("255", 1, 10), Err(Error::InvalidBase(1)));
    assert_eq!(convert("255", 0, 10), Err(Error::InvalidBase(0)));
    assert_eq!(convert("255", 40, 10), Err(Error::InvalidBase(40)));
}

#[test]
fn rejects_empty_or_whitespace_input() {
    assert_eq!(convert("", 10, 16), Err(Error::Empty));
    assert_eq!(convert("   ", 10, 16), Err(Error::Empty));
}

#[test]
fn rejects_numbers_that_overflow() {
    // 41 nines is far beyond i128::MAX (~1.7e38).
    let huge = "9".repeat(41);
    assert_eq!(convert(&huge, 10, 16), Err(Error::Overflow));
}