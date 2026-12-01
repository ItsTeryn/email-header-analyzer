import sys

from analyzer.auth import get_auth_results
from analyzer.checks import find_red_flags
from analyzer.hops import get_hops
from analyzer.parser import get_basic_fields, load_header
from analyzer.report import print_report


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <header_file>")
        sys.exit(1)

    msg = load_header(sys.argv[1])
    auth_results = get_auth_results(msg)

    print_report(
        fields=get_basic_fields(msg),
        hops=get_hops(msg),
        auth_results=auth_results,
        flags=find_red_flags(msg, auth_results),
    )


if __name__ == "__main__":
    main()
