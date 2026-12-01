# Australian CPI

Calculate total CPI percentage change for specified period.

## Install

Install with your favourite Python package manager. Replace `pip` with
`pipx`, `uv tool`, `uvx`, etc as desired:

    pip install cpi@git+https://github.com/swsphn/cpi.git

## Usage

Run `cpi --help` for help:

``` sh
cpi --help
# usage: cpi [-h] start_month [end_month]
# 
# Get CPI percentage change between two dates (inclusive)
# 
# positional arguments:
#   start_month  CPI start month in ISO format (YYYY-MM)
#   end_month    CPI end month in ISO format (YYYY-MM) (default: current month)
# 
# options:
#   -h, --help   show this help message and exit
```

For example to calculate the CPI percentage change from October 2025 to
the latest available month, run the following:

``` sh
cpi 2025-10
# WARNING: specified end month not equal to data end month: (2026-11 != 2026-09)
# Total CPI change from 2025-10 to 2026-09:
# 4.369%
```

Note that the ABS source data is typically missing the latest months.

To calculate the CPI percentage change between two specified periods,
simply specify both:

``` sh
cpi 2025-07 2026-06
# Total CPI change from 2025-07 to 2026-06:
# 3.847%
```

Note that the commentary is output to `stderr`, so if you just want the
CPI percentage and nothing else, you can pipe `stderr` to `/dev/null`:

``` sh
cpi 2025-07 2026-06 2>/dev/null
# 3.847%
```

## Contribute

Note: This package has no dependencies other Python itself. Please keep
it that way! Conveniently, this means that you can use whichever tool
you prefer to run the code when developing. Any of the following will
work:

``` sh
python3 -m src.cpi
# OR
poetry run cpi
# OR
uv run cpi
```

## Polars version

I intentionally wrote this using only Python standard library functions,
to avoid worrying about dependency updates. But I was curious to see how
much simpler the code would be if I used [Polars][]. Turns out, a lot
simpler! (Although curiously, the Polars version takes three times as
long to run!)

``` python
import polars as pl

start_period = "2025-10"
end_period = "2026-11"

url = f"https://data.api.abs.gov.au/rest/data/ABS,CPI,2.0.0/2.10001..50.M?startPeriod={start_period}&endPeriod={end_period}&dimensionAtObservation=AllDimensions&format=csv"

cpi = (
    pl.read_csv(url)
    .sort('TIME_PERIOD')
    .with_columns((pl.col('OBS_VALUE') / 100 + 1).alias('cpi_factor'))
    .filter(pl.col("TIME_PERIOD") >= "2025-10")
    .get_column('cpi_factor')
    .product() - 1
)

print(f"{cpi:.3%}")
```

[Polars]: https://docs.pola.rs/
