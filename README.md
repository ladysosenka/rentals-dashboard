# Scooter Operations Dashboard

A bilingual (English / Polish) operations dashboard for one week of e-scooter rental data. It covers when people ride, how much revenue each day brings, how productive the field team is, and which data problems need fixing before anyone trusts the totals.

[Live dashboard — EN](https://rentals-dashboard-v2bnqhnaytsjyehyjdrupz.streamlit.app/?lang=en) · [Dashboard — PL](https://rentals-dashboard-v2bnqhnaytsjyehyjdrupz.streamlit.app/?lang=pl) · [Portfolio](https://ladysosenka.github.io/portfolio-website/)

![Dashboard screenshot](docs/screenshot.png)

> **Context.** This started as a take-home analytics exercise in a recruitment process, which I first solved in Excel (pivot tables and formulas). I then rebuilt it in Python as an interactive dashboard. The company name has been removed and every vehicle identifier (QR code, VIN, licence plate) has been replaced with a made-up code.

## Key findings
- **Demand peaks on Friday (3,947 rides) and is lowest on Sunday (2,483).** That is a 59% difference, so fleet supply and shift cover should follow the weekly curve.
- **Weekdays show a commuter pattern** (08:00 and 17:00–19:00 peaks). **Weekends** have no morning peak and much more night riding.
- **02:00–05:00 is the service window.** The quietest hour (3 rides, Wednesday and Friday 03:00) is the cheapest time for battery swaps and rebalancing.
- **Revenue peaks on Saturday, not Friday.** Longer rides lift GMV per ride to €2.34.
- **Swap productivity differs by 42% across the team:** €1.29 vs €1.83 salary cost per swap on the same salary.
- **Two data quality issues:** a likely capture gap (Tuesday 08:00 has 15 rides vs ~188 normally), and 4 VINs registered twice under different QR codes and plates.

## Features
- KPI tiles, a weekday × hour demand heatmap, a weekday vs weekend profile, revenue, team productivity and data quality checks.
- **Scenario planner ("what if?")**: move sliders for the unlock fee, price per minute, promo discount and team productivity, and see the effect on weekly GMV, cost per swap and monthly swap capacity.
- **EN / PL switch.** Numbers are formatted for each language (`24,853.51` vs `24 853,51`). Add `?lang=pl` to the address to open the page in Polish.
- Every chart has hover tooltips and a "show as table" view. Chart colours were checked for colour-blind readers.
- Automated tests confirm every headline number matches the original Excel workbook.

## Run it
You need [uv](https://docs.astral.sh/uv/). From this folder:

```bash
uv run streamlit run app.py --server.address localhost
```

Your browser opens at http://localhost:8501. Stop the app with `Ctrl+C` in the Terminal.

## Test it
```bash
uv run pytest
```

## Project layout
| File | What it is |
|---|---|
| `app.py` | The web page (Streamlit). Display code only |
| `src/rentals_dashboard/analysis.py` | All the calculations: pivots, GMV formula, cost per swap, anomaly and duplicate checks |
| `src/rentals_dashboard/i18n.py` | Every text in English and Polish, plus number formatting |
| `scripts/extract_data.py` | Reads the original Excel once and writes the anonymised CSV files in `data/` |
| `data/` | Clean, anonymised CSV files the dashboard uses |
| `tests/test_analysis.py` | Checks the Python results against the Excel results |
| `.streamlit/config.toml` | Page colours and fonts |

The original workbook is **not** in this repository. To re-create `data/`, place it at `~/CodingLab/datasets/rentals-home-task/rentals_home_task.xlsx` and run `uv run python scripts/extract_data.py`.

## Method and assumptions
- GMV = (rides × unlock fee + rides × minutes × price per minute + pause and reservation minutes × their rates) × (1 − promo discount).
- Cost per swap = monthly gross salary (€2,900) ÷ (weekly swaps × 4). One month is taken as 4 working weeks.
- An hour is flagged as a possible data gap when it is below 25% of the median for the same hour on other weekdays.
- Scenario planner: ride numbers and lengths are kept constant (no price elasticity), so a price rise shows a best case. Team scenarios keep the same 6 people, 36 shifts a week and the same salary.
- The GMV inputs (11,250 rides) are a separate dataset from the hourly ride data (22,311 rides), so the two totals are not directly comparable.

## Built with
Python 3.12 · pandas · Plotly · Streamlit · pytest · uv

## What I learned
- How to turn an Excel workbook into a repeatable data pipeline: extract, then calculate, then display.
- How Excel tools map to pandas: pivot tables → `pivot_table`, `AVERAGE`/`SUM` by group → `groupby`, highlighting duplicates → `duplicated`.
- Testing analysis results against a trusted source (the original workbook).
- Building one app in two languages, including local number formats and Polish grammar.
- Turning analysis into decision support: sliders that answer "what if we change X?" and are tested to equal the actual week when nothing changes.
- Anonymising identifiers while keeping the patterns (duplicates) that the analysis needs.

## Po polsku

**Dashboard operacyjny hulajnóg** to dwujęzyczna analiza tygodnia danych z wypożyczalni: popytu, przychodów, wydajności zespołu terenowego i jakości danych.

Projekt zaczął się od zadania analitycznego rozwiązanego w Excelu. Przebudowałam je w Pythonie, aby obliczenia były powtarzalne, a wyniki można było filtrować i sprawdzać w interaktywnym dashboardzie.

- Mapa popytu według dnia i godziny pomaga planować obsadę i prace serwisowe.
- Analiza wskazuje możliwą lukę w danych oraz pojazdy z powielonymi identyfikatorami.
- Symulator „co jeśli” pokazuje wpływ cen, rabatów i produktywności przy jawnych założeniach.
- Identyfikatory pojazdów zostały zastąpione przykładowymi; oryginalnego skoroszytu nie ma w repozytorium.

[Otwórz wersję polską](https://rentals-dashboard-v2bnqhnaytsjyehyjdrupz.streamlit.app/?lang=pl). Lokalnie: `uv run streamlit run app.py --server.address localhost`. Testy: `uv run pytest`.

---
Author: **Monika Sosnowska** · [Portfolio](https://ladysosenka.github.io/portfolio-website/?lang=en)
