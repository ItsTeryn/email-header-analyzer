import shutil
import sys
import textwrap

from analyzer.auth import get_auth_results
from analyzer.checks import find_red_flags
from analyzer.hops import get_hops
from analyzer.parser import get_basic_fields, load_header


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <header_file>")
        sys.exit(1)

    msg = load_header(sys.argv[1])
    auth_results = get_auth_results(msg)
    width = shutil.get_terminal_size().columns

    print("=== Basic Fields ===")
    for name, value in get_basic_fields(msg).items():
        print(f"{name:12} {value}")

    print()
    print("=== Sender Path (first hop to last) ===")
    for hop in get_hops(msg):
        print(
            f"Hop {hop['hop']}: {hop['from']} "
            f"({hop['ip']}) -> {hop['by']}"
        )

    print()
    print("=== Authentication Results ===")
    for check, result in auth_results.items():
        print(f"{check.upper():6} {result}")

    print()
    print("=== Red Flags ===")
    flags = find_red_flags(msg, auth_results)
    if flags:
        for number, flag in enumerate(flags, start=1):
            line = f"{number}. {flag}"
            print(
                textwrap.fill(
                    line,
                    width=width,
                    subsequent_indent="   ",
                )
            )
        print()
        print(
            f"Found {len(flags)} red flag(s). "
            "Treat this email as suspicious."
        )
    else:
        print("No red flags found.")


if __name__ == "__main__":
    main()
