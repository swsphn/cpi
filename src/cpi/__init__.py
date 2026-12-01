import csv
import urllib.parse
import urllib.request
from datetime import date, datetime
from io import StringIO

ISO_MONTH_FMT = "%Y-%m"


def fromisoformats(iso_date: str) -> date:
    """Convert from various ISO formats to date

    Args:
        iso_date: A date string in one of the following ISO formats:
            - YYYY-MM-DD
            - YYYY-MM
            - YYYY
    """

    match len(iso_date):
        case 10:
            return date.fromisoformat(iso_date)
        case 7:
            return datetime.strptime(iso_date, "%Y-%m")
        case 4:
            return datetime.strptime(iso_date, "%Y")
        case _:
            raise ValueError("Date must be ISO format")


def month(input_date: date) -> str:
    "Return first day of month containing date"
    return date(input_date.year, input_date.month, 1)


def get_cpi_data(start_month: date, end_month: date) -> None:
    start_month = month(start_month)
    end_month = month(end_month)

    params = urllib.parse.urlencode(
        {
            "startPeriod": start_month.strftime(ISO_MONTH_FMT),
            "endPeriod": end_month.strftime(ISO_MONTH_FMT),
            "format": "csv",
        }
    )

    url = f"https://data.api.abs.gov.au/rest/data/ABS,CPI,2.0.0/2.10001..50.M?{params}"

    with urllib.request.urlopen(url) as f:
        csv_file = csv.DictReader(StringIO(f.read().decode("utf-8")))
        return csv_file
