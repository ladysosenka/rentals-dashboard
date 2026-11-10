"""Step 1: turn the raw Excel workbook into clean CSV files.

Why this script exists
----------------------
The original workbook is a recruitment take-home task. We keep it LOCAL ONLY
(in ~/CodingLab/datasets/, which never goes to GitHub). This script reads it once
and writes small, tidy CSV files into data/ - those are what the dashboard uses.

Vehicle identifiers (QR code, VIN, licence plate) are replaced with made-up
codes, so no real vehicle can be identified. Duplicates stay duplicates, so the
data-quality check still works exactly as in the original.

Run with:  uv run python scripts/extract_data.py
"""

from pathlib import Path

import pandas as pd

# Where the raw file lives (local only) and where the clean files go.
RAW_FILE = Path.home() / "CodingLab/datasets/rentals-home-task/rentals_home_task.xlsx"
OUT_DIR = Path(__file__).resolve().parent.parent / "data"

WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def read_block(sheet: str, rows: str, cols: str, header: int | None = 0) -> pd.DataFrame:
    """Read one rectangle of cells from a sheet, like selecting a range in Excel.

    rows: e.g. "7:175" (Excel row numbers, inclusive)
    cols: e.g. "A:C"   (Excel column letters)
    """
    first, last = (int(x) for x in rows.split(":"))
    return pd.read_excel(
        RAW_FILE,
        sheet_name=sheet,
        usecols=cols,
        skiprows=first - 1,  # pandas counts from 0, Excel from 1
        nrows=last - first + 1,
        header=header,
    )


def extract_rides() -> pd.DataFrame:
    """Finished rides per weekday and hour (168 rows = 7 days x 24 hours)."""
    df = read_block("Ride concentration", "7:175", "A:C")
    df.columns = ["weekday", "hour", "finished_rides"]
    df = df.dropna()
    df["hour"] = df["hour"].astype(int)
    df["finished_rides"] = df["finished_rides"].astype(int)
    # Sort Monday -> Sunday, then by hour (instead of alphabetical order).
    df["weekday"] = pd.Categorical(df["weekday"], categories=WEEKDAYS, ordered=True)
    return df.sort_values(["weekday", "hour"]).reset_index(drop=True)


def extract_swaps() -> pd.DataFrame:
    """Battery swaps per FOA (field team member) per day, in 'long' format.

    Long format = one row per FOA per day, instead of a wide grid.
    An empty cell means the person did not work that day (day off).
    """
    wide = read_block("Swaps per Shift", "7:13", "A:H")
    wide = wide.rename(columns={wide.columns[0]: "foa"})
    long = wide.melt(id_vars="foa", var_name="weekday", value_name="swaps")
    long = long.dropna(subset=["swaps"])  # drop days off
    long["swaps"] = long["swaps"].astype(int)
    long["weekday"] = pd.Categorical(long["weekday"], categories=WEEKDAYS, ordered=True)
    return long.sort_values(["foa", "weekday"]).reset_index(drop=True)


def extract_gmv_inputs() -> tuple[pd.DataFrame, pd.DataFrame]:
    """Price list and the daily inputs used to calculate GMV (revenue)."""
    prices = read_block("GMV", "6:9", "B:C", header=None)
    prices.columns = ["item", "eur"]

    daily = read_block("GMV", "11:16", "B:I")
    daily = daily.rename(columns={daily.columns[0]: "metric"}).set_index("metric")
    daily = daily.T  # flip: one row per weekday
    daily.index.name = "weekday"
    daily.columns = [
        "total_rides",
        "avg_minutes_per_ride",
        "pause_minutes",
        "reservation_minutes",
        "promo_discount",
    ]
    return prices, daily.reset_index()


def fake_codes(values: pd.Series, prefix: str) -> pd.Series:
    """Replace each distinct real value with a made-up code like 'VIN-0007'.

    The same real value always gets the same fake code, so duplicates are kept.
    """
    mapping = {real: f"{prefix}-{i:04d}" for i, real in enumerate(values.unique(), start=1)}
    return values.map(mapping)


def extract_vehicles() -> pd.DataFrame:
    """The fleet register (one row per vehicle record), anonymised."""
    df = read_block("Vehicle Registration", "8:157", "B:D")
    df.columns = ["qr", "vin", "license_plate"]
    df = df.dropna(how="all")
    df["qr"] = fake_codes(df["qr"].astype(str), "QR")
    df["vin"] = fake_codes(df["vin"].astype(str), "VIN")
    df["license_plate"] = fake_codes(df["license_plate"].astype(str), "PLATE")
    df.insert(0, "record_no", range(1, len(df) + 1))
    return df


def main() -> None:
    OUT_DIR.mkdir(exist_ok=True)
    prices, gmv_daily = extract_gmv_inputs()
    outputs = {
        "rides_by_hour.csv": extract_rides(),
        "swaps_by_shift.csv": extract_swaps(),
        "gmv_prices.csv": prices,
        "gmv_daily_inputs.csv": gmv_daily,
        "vehicles.csv": extract_vehicles(),
    }
    for name, df in outputs.items():
        df.to_csv(OUT_DIR / name, index=False)
        print(f"wrote data/{name:<22} {len(df):>4} rows")


if __name__ == "__main__":
    main()
