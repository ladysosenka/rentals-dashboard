"""Check that the Python numbers match the original Excel workbook.

Each expected value below was read from the finished Excel task.
Run with:  uv run pytest
"""

import pytest

from rentals_dashboard import analysis as a

DATA = a.load_data()


def test_total_finished_rides():
    assert DATA["rides_by_hour"]["finished_rides"].sum() == 22311


def test_busiest_and_quietest_day():
    by_day = a.rides_by_weekday(DATA["rides_by_hour"])
    assert by_day.idxmax() == "Friday" and by_day.max() == 3947
    assert by_day.idxmin() == "Sunday" and by_day.min() == 2483


def test_quietest_hour_is_a_tie_at_3am():
    low = a.quietest_slots(DATA["rides_by_hour"])
    assert set(low["weekday"]) == {"Wednesday", "Friday"}
    assert set(low["hour"]) == {3}
    assert set(low["finished_rides"]) == {3}


def test_tuesday_8am_is_flagged_as_anomaly():
    flagged = a.find_anomalies(DATA["rides_by_hour"])
    assert len(flagged) == 1
    assert flagged.iloc[0]["weekday"] == "Tuesday" and flagged.iloc[0]["hour"] == 8


def test_gmv_matches_excel():
    gmv = a.gmv_by_day(DATA["gmv_daily_inputs"], DATA["gmv_prices"]).set_index("weekday")
    assert gmv["gmv"].sum() == pytest.approx(24853.5105)
    assert gmv.loc["Monday", "gmv"] == pytest.approx(2550.94)
    assert gmv["gmv"].idxmax() == "Saturday"


def test_swaps_summary_matches_excel():
    s = a.swaps_summary(DATA["swaps_by_shift"]).set_index("foa")
    assert s["weekly_swaps"].sum() == 2943
    assert s["weekly_swaps"].idxmax() == "FOA 5" and s["weekly_swaps"].max() == 561
    assert s.loc["FOA 5", "avg_per_shift"] == pytest.approx(93.5)
    assert s.loc["FOA 1", "cost_per_swap"] == pytest.approx(1.330275229)
    assert s.loc["FOA 6", "cost_per_swap"] == pytest.approx(1.830808081)
    assert s["shifts"].sum() == 36


def test_team_cost_and_lowest_shift():
    assert a.team_cost_per_swap(DATA["swaps_by_shift"]) == pytest.approx(1.478083588)
    low = a.lowest_shift(DATA["swaps_by_shift"])
    assert (low["foa"], low["weekday"], low["swaps"]) == ("FOA 3", "Friday", 45)


def test_four_duplicate_vins_in_149_records():
    vehicles = DATA["vehicles"]
    assert len(vehicles) == 149
    assert a.duplicate_counts(vehicles)["vin"] == 4


def test_scenario_with_no_changes_equals_actual():
    actual = a.gmv_by_day(DATA["gmv_daily_inputs"], DATA["gmv_prices"])["gmv"].sum()
    same = a.gmv_scenario(DATA["gmv_daily_inputs"], DATA["gmv_prices"])["gmv"].sum()
    assert same == pytest.approx(actual)


def test_scenario_without_discount_is_5_percent_higher_gross():
    no_promo = a.gmv_scenario(DATA["gmv_daily_inputs"], DATA["gmv_prices"], promo_discount=0)
    assert no_promo["gmv"].sum() == pytest.approx(24853.5105 / 0.95)


def test_cost_per_swap_at_current_average_matches_team_cost():
    swaps = DATA["swaps_by_shift"]
    current_avg = swaps["swaps"].mean()
    assert a.cost_per_swap_at(current_avg, swaps) == pytest.approx(a.team_cost_per_swap(swaps))
