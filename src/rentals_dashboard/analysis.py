"""All the calculations behind the dashboard. No display code here.

Every function takes a table (a pandas DataFrame) and returns a number or a
smaller table. Keeping maths separate from display means we can test each
number against the original Excel workbook (see tests/test_analysis.py).
"""

from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[2] / "data"
WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

# Business assumptions (same as in the Excel task)
MONTHLY_GROSS_SALARY_EUR = 2900
WEEKS_PER_MONTH = 4  # assumption: one month = 4 working weeks
SHIFT_HOURS = 8


# ---------------------------------------------------------------- loading data
def load_data(data_dir: Path = DATA_DIR) -> dict[str, pd.DataFrame]:
    """Read the clean CSV files produced by scripts/extract_data.py."""
    tables = {
        name: pd.read_csv(data_dir / f"{name}.csv")
        for name in ["rides_by_hour", "swaps_by_shift", "gmv_prices", "gmv_daily_inputs", "vehicles"]
    }
    # Make weekdays sort Monday -> Sunday everywhere (not alphabetically).
    for name in ["rides_by_hour", "swaps_by_shift", "gmv_daily_inputs"]:
        tables[name]["weekday"] = pd.Categorical(
            tables[name]["weekday"], categories=WEEKDAYS, ordered=True
        )
    return tables


# ---------------------------------------------------------------- demand
def rides_pivot(rides: pd.DataFrame) -> pd.DataFrame:
    """Hour x weekday grid of finished rides - the Excel pivot table."""
    return rides.pivot_table(
        index="hour", columns="weekday", values="finished_rides", aggfunc="sum", observed=False
    )


def rides_by_weekday(rides: pd.DataFrame) -> pd.Series:
    return rides.groupby("weekday", observed=False)["finished_rides"].sum()


def rides_by_hour(rides: pd.DataFrame) -> pd.Series:
    return rides.groupby("hour")["finished_rides"].sum()


def quietest_slots(rides: pd.DataFrame) -> pd.DataFrame:
    """All weekday+hour slots that share the lowest ride count (there can be ties)."""
    low = rides["finished_rides"].min()
    return rides[rides["finished_rides"] == low]


def hourly_profile(rides: pd.DataFrame) -> pd.DataFrame:
    """Average rides per hour for a typical weekday vs a typical weekend day."""
    df = rides.copy()
    df["day_type"] = df["weekday"].isin(["Saturday", "Sunday"]).map(
        {True: "weekend", False: "weekday"}
    )
    return df.pivot_table(index="hour", columns="day_type", values="finished_rides", aggfunc="mean")


def find_anomalies(rides: pd.DataFrame, threshold: float = 0.25) -> pd.DataFrame:
    """Flag slots far below the same hour on other weekdays (possible missing data).

    For each Mon-Fri slot we compare it with the median of the same hour on the
    other weekdays. If it is below 25% of that median (and the median is busy,
    > 50 rides), we flag it. Weekends are skipped: they naturally look different.
    """
    weekdays = rides[~rides["weekday"].isin(["Saturday", "Sunday"])]
    flagged = []
    for _, row in weekdays.iterrows():
        others = weekdays[(weekdays["hour"] == row["hour"]) & (weekdays["weekday"] != row["weekday"])]
        typical = others["finished_rides"].median()
        if typical > 50 and row["finished_rides"] < threshold * typical:
            flagged.append({**row.to_dict(), "typical": typical})
    return pd.DataFrame(flagged)


# ---------------------------------------------------------------- revenue (GMV)
def gmv_by_day(daily: pd.DataFrame, prices: pd.DataFrame) -> pd.DataFrame:
    """Gross Merchandise Value per day - the same formula as the Excel GMV tab:

    (rides x unlock fee + rides x minutes x price/min
     + pause minutes x pause rate + reservation minutes x reservation rate)
    x (1 - promo discount)
    """
    p = dict(zip(prices["item"], prices["eur"]))
    df = daily.copy()
    gross = (
        df["total_rides"] * p["Unlock fee"]
        + df["total_rides"] * df["avg_minutes_per_ride"] * p["Price per minute"]
        + df["pause_minutes"] * p["Pause rate per minute"]
        + df["reservation_minutes"] * p["Reservation rate per minute"]
    )
    df["gmv"] = gross * (1 - df["promo_discount"])
    df["gmv_per_ride"] = df["gmv"] / df["total_rides"]
    return df


def gmv_scenario(
    daily: pd.DataFrame,
    prices: pd.DataFrame,
    unlock_fee: float | None = None,
    price_per_minute: float | None = None,
    promo_discount: float | None = None,
) -> pd.DataFrame:
    """'What if' version of gmv_by_day: change a price or the discount, keep the rest.

    Leave an argument as None to keep the original value.
    IMPORTANT ASSUMPTION: the number and length of rides stay the same. In real
    life higher prices usually mean fewer rides, so read this as an upper bound.
    """
    new_prices = prices.copy().set_index("item")
    if unlock_fee is not None:
        new_prices.loc["Unlock fee", "eur"] = unlock_fee
    if price_per_minute is not None:
        new_prices.loc["Price per minute", "eur"] = price_per_minute
    new_daily = daily.copy()
    if promo_discount is not None:
        new_daily["promo_discount"] = promo_discount
    return gmv_by_day(new_daily, new_prices.reset_index())


# ---------------------------------------------------------------- field team
def cost_per_swap_at(avg_swaps_per_shift: float, swaps: pd.DataFrame) -> float:
    """Team cost per swap if every shift reached `avg_swaps_per_shift`.

    Same people and the same number of shifts as in the data; only productivity changes.
    """
    n_people = swaps["foa"].nunique()
    monthly_salaries = n_people * MONTHLY_GROSS_SALARY_EUR
    monthly_swaps = avg_swaps_per_shift * len(swaps) * WEEKS_PER_MONTH
    return monthly_salaries / monthly_swaps



def swaps_summary(swaps: pd.DataFrame) -> pd.DataFrame:
    """Per FOA: weekly swaps, shifts worked, average per shift, salary cost per swap."""
    s = swaps.groupby("foa").agg(
        weekly_swaps=("swaps", "sum"),
        shifts=("swaps", "count"),
        avg_per_shift=("swaps", "mean"),
    )
    s["cost_per_swap"] = MONTHLY_GROSS_SALARY_EUR / (s["weekly_swaps"] * WEEKS_PER_MONTH)
    return s.reset_index()


def team_cost_per_swap(swaps: pd.DataFrame) -> float:
    """Whole team: total monthly salary / total monthly swaps."""
    n_people = swaps["foa"].nunique()
    return (n_people * MONTHLY_GROSS_SALARY_EUR) / (swaps["swaps"].sum() * WEEKS_PER_MONTH)


def lowest_shift(swaps: pd.DataFrame) -> pd.Series:
    return swaps.loc[swaps["swaps"].idxmin()]


# ---------------------------------------------------------------- data quality
def duplicate_records(vehicles: pd.DataFrame) -> pd.DataFrame:
    """Every record whose QR, VIN or licence plate appears more than once."""
    parts = []
    for col in ["qr", "vin", "license_plate"]:
        dup = vehicles[vehicles.duplicated(col, keep=False)].copy()
        dup["duplicated_field"] = col
        parts.append(dup)
    return pd.concat(parts).sort_values(["duplicated_field", "vin", "record_no"])


def duplicate_counts(vehicles: pd.DataFrame) -> dict[str, int]:
    """How many distinct values are duplicated in each identifier column."""
    return {
        col: int((vehicles[col].value_counts() > 1).sum())
        for col in ["qr", "vin", "license_plate"]
    }
