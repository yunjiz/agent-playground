use std::env;
use std::process;

use base_conv::convert;

const USAGE: &str = "usage: base-conv <number> [from-base] [to-base]";

fn main() {
    let args: Vec<String> = env::args().skip(1).collect();

    if args.iter().any(|arg| arg == "-h" || arg == "--help") {
        print_help();
        process::exit(0);
    }

    let (value, from, to) = match parse_args(&args) {
        Ok(triple) => triple,
        Err(message) => {
            eprintln!("error: {message}");
            eprintln!("{USAGE}");
            process::exit(1);
        }
    };

    match convert(&value, from, to) {
        Ok(result) => println!("{result}"),
        Err(err) => {
            eprintln!("error: {err}");
            process::exit(1);
        }
    }
}

/// Parses the command line into `(value, from_base, to_base)`.
fn parse_args(args: &[String]) -> Result<(String, u32, u32), String> {
    if args.is_empty() {
        return Err("expected a number to convert".to_string());
    }
    if args.len() > 3 {
        return Err("too many arguments".to_string());
    }

    let value = args[0].clone();
    let from = match args.get(1) {
        Some(raw) => parse_base(raw)?,
        None => 10,
    };
    let to = match args.get(2) {
        Some(raw) => parse_base(raw)?,
        None => 10,
    };
    Ok((value, from, to))
}

/// Parses a base argument, which must be a plain non-negative integer.
fn parse_base(raw: &str) -> Result<u32, String> {
    raw.parse::<u32>()
        .map_err(|_| format!("'{raw}' is not a valid base"))
}

fn print_help() {
    println!("{USAGE}");
    println!();
    println!("Converts an integer from one base to another (bases 2 to 36).");
    println!("Digits above 9 are rendered in lowercase (a to z).");
    println!();
    println!("Arguments:");
    println!("  <number>      the integer to convert");
    println!("  [from-base]   base the number is written in (default: 10)");
    println!("  [to-base]     base to render the result in (default: 10)");
    println!();
    println!("Examples:");
    println!("  base-conv FF 16 10      -> 255");
    println!("  base-conv 255 10 16     -> ff");
    println!("  base-conv -255 10 2     -> -11111111");
}