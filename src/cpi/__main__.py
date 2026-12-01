import argparse
import sys
from datetime import date

from . import fromisoformats, get_cpi_data


def get_args():
    parser = argparse.ArgumentParser(
        description="Get CPI percentage change between two dates (inclusive)",
    )

    parser.add_argument("start_month", help="CPI start month in ISO format (YYYY-MM)")
    parser.add_argument(
        "end_month",
        nargs="?",
        default=date.today().isoformat(),
        help="CPI end month in ISO format (YYYY-MM) (default: current month)",
    )

    return parser.parse_args()


def main():
    args = get_args()
    start_month = fromisoformats(args.start_month)
    end_month = fromisoformats(args.end_month)

    cpi_data = sorted(
        get_cpi_data(start_month, end_month), key=lambda r: r["TIME_PERIOD"]
    )

    cpi_factor = 1
    for row in cpi_data:
        cpi_value = float(row["OBS_VALUE"])
        cpi_factor *= 1 + cpi_value / 100

    actual_start_month = cpi_data[0]["TIME_PERIOD"]
    actual_end_month = cpi_data[-1]["TIME_PERIOD"]

    cpi_ratio = cpi_factor - 1

    specified_end_month = end_month.strftime("%Y-%m")
    if actual_end_month != specified_end_month:
        print(
            "WARNING: specified end month not equal to data end month: "
            f"({specified_end_month} != {actual_end_month})",
            file=sys.stderr,
        )

    print(
        f"Total CPI change from {actual_start_month} to {actual_end_month}:",
        file=sys.stderr,
    )

    print(f"{cpi_ratio:.3%}")


if __name__ == "__main__":
    main()
