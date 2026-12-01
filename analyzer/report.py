from rich.console import Console
from rich.markup import escape
from rich.panel import Panel
from rich.table import Table

console = Console()

AUTH_COLORS = {
    "pass": "green",
    "fail": "red",
    "softfail": "yellow",
    "none": "yellow",
    "not found": "dim",
}


def get_verdict(flag_count):
    """Turn the number of red flags into a verdict and color."""
    if flag_count == 0:
        return "LOOKS CLEAN", "green"
    if flag_count <= 2:
        return "SUSPICIOUS", "yellow"
    return "LIKELY PHISHING", "red"


def print_report(fields, hops, auth_results, flags):
    """Print the full analysis as a clean, colored report.

    Every value from the email goes through escape() so an
    attacker can't sneak rich formatting codes into the report.
    """
    # Verdict banner
    verdict, color = get_verdict(len(flags))
    console.print(
        Panel(
            f"[bold]{verdict}[/bold]\n"
            f"{len(flags)} red flag(s) found",
            title="Email Header Analyzer",
            border_style=color,
            style=f"bold {color}",
        )
    )

    # Basic fields
    table = Table(title="Basic Fields", show_header=False)
    table.add_column("Field", style="cyan")
    table.add_column("Value")
    for name, value in fields.items():
        table.add_row(name, escape(str(value)))
    console.print(table)

    # Sender path
    path = Table(title="Sender Path (first hop to last)")
    path.add_column("Hop", justify="center")
    path.add_column("From")
    path.add_column("IP")
    path.add_column("To")
    for hop in hops:
        path.add_row(
            str(hop["hop"]),
            escape(hop["from"]),
            escape(hop["ip"]),
            escape(hop["by"]),
        )
    console.print(path)

    # Authentication results
    auth = Table(title="Authentication Results", min_width=30)
    auth.add_column("Check", style="cyan")
    auth.add_column("Result")
    for check, result in auth_results.items():
        result_color = AUTH_COLORS.get(result, "white")
        auth.add_row(
            check.upper(),
            f"[{result_color}]{escape(result)}[/]",
        )
    console.print(auth)

    # Red flags
    if flags:
        grid = Table.grid(padding=(0, 1))
        grid.add_column(justify="right", style="bold red")
        grid.add_column()
        for number, flag in enumerate(flags, start=1):
            grid.add_row(f"{number}.", escape(flag))
        console.print(
            Panel(grid, title="Red Flags", border_style="red")
        )
    else:
        console.print(
            Panel(
                "No red flags found.",
                title="Red Flags",
                border_style="green",
            )
        )
