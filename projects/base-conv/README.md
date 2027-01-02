# base-conv

A tiny, dependency-free command-line tool that converts an integer from one
numeric base to another (radix 2 to 36). Digits above 9 are rendered in
lowercase, matching Rust's own `to_str` / `from_str_radix` convention.

## Requirements

- Rust (any recent stable toolchain; developed with 1.101)

No external crates are used.

## Setup

From this project folder:

```bash
cargo fetch --locked
```

## Build and run

```bash
cargo run --quiet -- FF 16 10      # -> 255
cargo run --quiet -- 255 10 16     # -> ff
cargo run --quiet -- -255 10 2     # -> -11111111
cargo run --quiet -- --help        # full usage
```

## Run the tests

```bash
cargo test --locked
```

## Usage

```text
usage: base-conv <number> [from-base] [to-base]
```

- `<number>` — the integer to convert. May carry a leading `+` or `-` sign;
  surrounding whitespace is ignored.
- `[from-base]` — the base the number is written in. Defaults to `10`.
- `[to-base]` — the base to render the result in. Defaults to `10`.

Both bases must be in `2..=36`; anything else fails with a clear error.

### Examples

```text
base-conv FF 16 10      -> 255
base-conv ff 16 10      -> 255
base-conv 255 10 16     -> ff
base-conv 101 2 10      -> 5
base-conv zz 36 10      -> 1295
base-conv -255 10 16    -> -ff
base-conv 12 2 10       -> error: the input has a digit that is not valid for its base
base-conv 255 10 37     -> error: base 37 is not supported; bases must be between 2 and 36
```

## Errors

Invalid input is reported with a descriptive message and a non-zero exit code:

- `base N is not supported; bases must be between 2 and 36`
- `the number to convert is empty`
- `the input has a digit that is not valid for its base`
- `the input number is too large to convert`