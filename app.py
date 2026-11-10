"""Rentals Operations Dashboard - the web page.

Run with:  uv run streamlit run app.py

This file only DISPLAYS things. All maths lives in src/rentals_dashboard/analysis.py,
all words live in src/rentals_dashboard/i18n.py (English + Polish).
Open the page with ?lang=pl at the end of the address to start in Polish.
"""

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from rentals_dashboard import analysis as a
from rentals_dashboard.i18n import (
    WEEKDAY_NAMES,
    WEEKDAY_PL_LOCATIVE,
    WEEKDAY_SHORT,
    fmt_eur,
    fmt_num,
    fmt_pct,
    t,
)

PORTFOLIO_URL = "https://ladysosenka.github.io/portfolio-website/"

# ------------------------------------------------------------------ colours
# Same palette as the portfolio website (Scandinavian / hygge).
# The two chart colours were checked with a colour-blindness validator.
INK = "#2b211b"          # main text (espresso)
INK_MUTED = "#6b5d52"    # secondary text
GRID = "#e6ddd0"         # hairline grid
SERIES_1 = "#a8582f"     # cinnamon - every single-series chart
SERIES_2 = "#3b7cb8"     # blue - second series (weekend)
HEAT = [                 # one-hue sequential ramp: light = few rides, dark = many
    [0.0, "#f8efe6"], [0.25, "#ecc9ab"], [0.5, "#d69a6f"],
    [0.75, "#ae6236"], [1.0, "#5e2c12"],
]

st.set_page_config(page_title="Rentals Operations Dashboard", page_icon="🛴", layout="wide")

# A little CSS for the KPI tiles and spacing (CSS = the styling language of web pages).
st.markdown(
    f"""
<style>
  .block-container {{ padding-top: 2.2rem; max-width: 1250px; }}
  h1 {{ font-size: 2.4rem !important; }}
  h2 {{ font-size: 1.6rem !important; }}
  hr {{ background-color: {GRID} !important; }}
  .kpi {{ border-top: 1px solid {GRID}; padding: .7rem 0 .4rem; }}
  .kpi .label {{ font-size: .78rem; letter-spacing: .06em; text-transform: uppercase; color: {INK_MUTED}; }}
  .kpi .value {{ font-family: 'Fraunces', serif; font-size: 1.85rem; color: {INK}; line-height: 1.25; }}
  .kpi .note {{ font-size: .82rem; color: {INK_MUTED}; }}
  .insight h4 {{ font-size: 1.02rem; margin: 0 0 .25rem 0; padding: 0; }}
  .insight p {{ color: {INK_MUTED}; font-size: .93rem; margin-bottom: 1.1rem; }}
  .context {{ color: {INK_MUTED}; font-size: .85rem; border-left: 2px solid {SERIES_1}; padding-left: .7rem; }}
</style>
""",
    unsafe_allow_html=True,
)


# ------------------------------------------------------------------ data
@st.cache_data  # read the files once, not on every click
def get_data() -> dict[str, pd.DataFrame]:
    return a.load_data()


data = get_data()
rides = data["rides_by_hour"]
swaps = data["swaps_by_shift"]
vehicles = data["vehicles"]
gmv = a.gmv_by_day(data["gmv_daily_inputs"], data["gmv_prices"])
team = a.swaps_summary(swaps)
by_day = a.rides_by_weekday(rides)
low_slots = a.quietest_slots(rides)
anomalies = a.find_anomalies(rides)
dupes = a.duplicate_records(vehicles)
dupe_counts = a.duplicate_counts(vehicles)
low_shift = a.lowest_shift(swaps)

# ------------------------------------------------------------------ language
start_lang = "PL" if st.query_params.get("lang", "en").lower() == "pl" else "EN"
head_left, head_right = st.columns([5, 1])
with head_right:
    choice = st.segmented_control(
        "Language / Język", ["EN", "PL"], default=start_lang, label_visibility="collapsed"
    )
lang = (choice or start_lang).lower()
st.query_params["lang"] = lang  # keeps the choice in the address, so links share it

day = WEEKDAY_NAMES[lang]  # full day names in the chosen language
short = WEEKDAY_SHORT[lang]


def day_in(d: str) -> str:
    """'on Friday' for sentences: English keeps the name, Polish needs 'w piątek'."""
    return d if lang == "en" else WEEKDAY_PL_LOCATIVE[d]


with head_left:
    st.title(t("title", lang))
    st.markdown(t("subtitle", lang))
st.markdown(f'<p class="context">{t("context_note", lang)}</p>', unsafe_allow_html=True)


# ------------------------------------------------------------------ KPI tiles
def kpi(col, label: str, value: str, note: str) -> None:
    col.markdown(
        f'<div class="kpi"><div class="label">{label}</div>'
        f'<div class="value">{value}</div><div class="note">{note}</div></div>',
        unsafe_allow_html=True,
    )


busiest, quietest = by_day.idxmax(), by_day.idxmin()
total_gmv = gmv["gmv"].sum()
top = team.loc[team["weekly_swaps"].idxmax()]
avg_shift = swaps["swaps"].mean()

c = st.columns(5)
kpi(c[0], t("kpi_rides", lang), fmt_num(by_day.sum(), lang), t("kpi_rides_help", lang))
kpi(c[1], t("kpi_busiest", lang), day[busiest], t("rides_unit", lang, n=fmt_num(by_day.max(), lang)))
kpi(c[2], t("kpi_quietest", lang), day[quietest], t("rides_unit", lang, n=fmt_num(by_day.min(), lang)))
kpi(c[3], t("kpi_gmv", lang), fmt_eur(total_gmv, lang), t("kpi_gmv_help", lang))
kpi(c[4], t("kpi_gmv_ride", lang), fmt_eur(total_gmv / gmv["total_rides"].sum(), lang), t("kpi_gmv_ride_help", lang))

c = st.columns(5)
kpi(c[0], t("kpi_swaps", lang), fmt_num(swaps["swaps"].sum(), lang),
    t("kpi_swaps_help", lang, people=swaps["foa"].nunique(), shifts=len(swaps)))
kpi(c[1], t("kpi_top", lang), top["foa"], t("swaps_unit", lang, n=top["weekly_swaps"]))
kpi(c[2], t("kpi_cost", lang), fmt_eur(a.team_cost_per_swap(swaps), lang), t("kpi_cost_help", lang))
kpi(c[3], t("kpi_low_shift", lang), str(low_shift["swaps"]),
    t("kpi_low_shift_help", lang, avg=fmt_num(avg_shift, lang)))
kpi(c[4], t("kpi_dupes", lang), str(dupe_counts["vin"]), t("kpi_dupes_help", lang, n=len(vehicles)))


# ------------------------------------------------------------------ insights
st.header(t("sec_insights", lang), divider="gray")

best = team.loc[team["avg_per_shift"].idxmax()]
worst = team.loc[team["avg_per_shift"].idxmin()]
gmv_top = gmv.loc[gmv["gmv"].idxmax()]
gap = anomalies.iloc[0] if len(anomalies) else None
low_days = list(low_slots["weekday"].astype(str))
low_hour = int(low_slots["hour"].iloc[0])

values = dict(
    busiest=day[busiest], quietest=day[quietest],
    busiest_pl=day_in(busiest), quietest_pl=day_in(quietest),
    busiest_n=fmt_num(by_day.max(), lang), quietest_n=fmt_num(by_day.min(), lang),
    spread=fmt_pct(by_day.max() / by_day.min() - 1, lang),
    low_slots=" and ".join(f"{d} {low_hour:02d}:00" for d in low_days),
    low_slots_pl=" i ".join(day[d] if i == 0 else day[d].lower() for i, d in enumerate(low_days)) + f" o {low_hour}:00",
    low_n=int(low_slots["finished_rides"].iloc[0]),
    gmv_top=day[gmv_top["weekday"]], gmv_top_pl=day_in(gmv_top["weekday"]),
    gmv_top_min=fmt_num(gmv_top["avg_minutes_per_ride"], lang, 1),
    gmv_top_ride=fmt_eur(gmv_top["gmv_per_ride"], lang), gmv_top_val=fmt_eur(gmv_top["gmv"], lang, 0),
    gap=fmt_pct(best["avg_per_shift"] / worst["avg_per_shift"] - 1, lang),
    best=best["foa"], worst=worst["foa"],
    best_avg=fmt_num(best["avg_per_shift"], lang, 1), worst_avg=fmt_num(worst["avg_per_shift"], lang, 1),
    best_cost=fmt_eur(best["cost_per_swap"], lang), worst_cost=fmt_eur(worst["cost_per_swap"], lang),
    gap_day=day[gap["weekday"]] if gap is not None else "-",
    gap_day_pl=day_in(gap["weekday"]) if gap is not None else "-",
    gap_hour=f"{int(gap['hour']):02d}" if gap is not None else "-",
    dupes=dupe_counts["vin"],
)

cols = st.columns(3)
for i in range(1, 7):
    cols[(i - 1) % 3].markdown(
        f'<div class="insight"><h4>{t(f"ins{i}_t", lang, **values)}</h4>'
        f'<p>{t(f"ins{i}", lang, **values)}</p></div>',
        unsafe_allow_html=True,
    )


# ------------------------------------------------------------------ chart helpers
def style(fig: go.Figure, title: str, height: int = 340) -> go.Figure:
    """Shared, quiet chart styling: hairline grid, no heavy borders."""
    fig.update_layout(
        title=dict(text=title, font=dict(size=15, color=INK), x=0, xanchor="left"),
        height=height,
        margin=dict(l=10, r=10, t=50, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Figtree, sans-serif", color=INK_MUTED, size=12),
        hoverlabel=dict(bgcolor="white", font_color=INK, bordercolor=GRID),
        showlegend=False,
    )
    fig.update_xaxes(showgrid=False, linecolor=GRID, ticks="")
    fig.update_yaxes(gridcolor=GRID, zeroline=False, linecolor=GRID)
    return fig


def bar(x, y, title: str, y_label: str, value_fmt, horizontal: bool = False) -> go.Figure:
    """One-colour bar chart with a hover tooltip on every bar."""
    texts = [value_fmt(v) for v in y]
    if horizontal:
        trace = go.Bar(y=x, x=y, orientation="h", customdata=texts,
                       hovertemplate="%{y}: %{customdata}<extra></extra>")
    else:
        trace = go.Bar(x=x, y=y, customdata=texts,
                       hovertemplate="%{x}: %{customdata}<extra></extra>")
    fig = go.Figure(trace)
    fig.update_traces(marker_color=SERIES_1, marker_cornerradius=4)
    fig.update_layout(bargap=0.55)
    style(fig, title)
    if horizontal:
        fig.update_xaxes(title=y_label, showgrid=True, gridcolor=GRID)
        fig.update_yaxes(showgrid=False, autorange="reversed")
    else:
        fig.update_yaxes(title=y_label)
    return fig


# ------------------------------------------------------------------ demand
st.header(t("sec_demand", lang), divider="gray")

grid = a.rides_pivot(rides).T  # rows = weekdays, columns = hours
hours = [f"{h:02d}:00" for h in grid.columns]
heat = go.Figure(
    go.Heatmap(
        z=grid.values, x=hours, y=[day[d] for d in grid.index],
        colorscale=HEAT, xgap=2, ygap=2,
        colorbar=dict(title=dict(text=t("ax_rides", lang), side="right"), thickness=10, outlinewidth=0),
        hovertemplate="%{y} %{x}: <b>%{z}</b><extra></extra>",
    )
)
style(heat, t("ch_heatmap", lang), height=360)
heat.update_yaxes(autorange="reversed", showgrid=False)
heat.update_xaxes(tickangle=0, dtick=2)


def outline(weekday: str, hour: int, dash: str) -> None:
    """Draw a box around one heatmap cell to point at it."""
    y = list(grid.index).index(weekday)
    heat.add_shape(type="rect", x0=hour - 0.5, x1=hour + 0.5, y0=y - 0.5, y1=y + 0.5,
                   line=dict(color=INK, width=2, dash=dash))


heat.update_xaxes(type="category")
for _, r in low_slots.iterrows():
    outline(r["weekday"], int(r["hour"]), "solid")
for _, r in anomalies.iterrows():
    outline(r["weekday"], int(r["hour"]), "dot")
st.plotly_chart(heat, use_container_width=True)
st.caption(t("ch_heatmap_note", lang))

left, right = st.columns(2)
with left:
    fig = bar([short[d] for d in by_day.index], by_day.values, t("ch_by_day", lang),
              t("ax_rides", lang), lambda v: fmt_num(v, lang))
    st.plotly_chart(fig, use_container_width=True)
with right:
    prof = a.hourly_profile(rides)
    fig = go.Figure()
    for key, color in [("weekday", SERIES_1), ("weekend", SERIES_2)]:
        fig.add_trace(go.Scatter(
            x=prof.index, y=prof[key], name=t(key, lang), mode="lines",
            line=dict(color=color, width=2),
            hovertemplate="%{x}:00 · %{y:.0f}<extra>" + t(key, lang) + "</extra>",
        ))
        # Direct label where each line stands out (weekday: 08:00 commute peak,
        # weekend: night rides), so colour is not the only clue.
        at = 8 if key == "weekday" else 1
        fig.add_annotation(x=at, y=prof[key].loc[at], text=t(key, lang).split(" (")[0],
                           yanchor="bottom", showarrow=False, font=dict(color=INK, size=11), yshift=8)
    style(fig, t("ch_profile", lang))
    fig.update_layout(showlegend=True, hovermode="x unified",
                      legend=dict(orientation="h", y=1.02, x=0, yanchor="bottom", title=None),
                      margin=dict(t=80))
    fig.update_xaxes(title=t("ax_hour", lang), dtick=3, range=[0, 23])
    fig.update_yaxes(title=t("ax_avg_rides", lang))
    st.plotly_chart(fig, use_container_width=True)

with st.expander(t("show_table", lang)):
    table = a.rides_pivot(rides)
    table.columns = [day[d] for d in table.columns]
    st.dataframe(table, use_container_width=True)


# ------------------------------------------------------------------ revenue
st.header(t("sec_revenue", lang), divider="gray")
left, right = st.columns(2)
with left:
    st.plotly_chart(bar([short[d] for d in gmv["weekday"]], gmv["gmv"], t("ch_gmv", lang),
                        t("ax_eur", lang), lambda v: fmt_eur(v, lang)), use_container_width=True)
with right:
    fig = bar([short[d] for d in gmv["weekday"]], gmv["gmv_per_ride"], t("ch_gmv_ride", lang),
              t("ax_eur", lang), lambda v: fmt_eur(v, lang))
    fig.update_yaxes(range=[0, gmv["gmv_per_ride"].max() * 1.15])
    st.plotly_chart(fig, use_container_width=True)
st.caption(t("gmv_note", lang, rides=fmt_num(gmv["total_rides"].sum(), lang)))

with st.expander(t("show_table", lang)):
    shown = gmv.copy()
    shown["weekday"] = shown["weekday"].map(day)
    st.dataframe(shown.round(2), use_container_width=True, hide_index=True)


# ------------------------------------------------------------------ field team
st.header(t("sec_team", lang), divider="gray")
left, right = st.columns(2)
with left:
    st.plotly_chart(bar(team["foa"], team["weekly_swaps"], t("ch_swaps", lang), t("ax_swaps", lang),
                        lambda v: fmt_num(v, lang), horizontal=True), use_container_width=True)
with right:
    st.plotly_chart(bar(team["foa"], team["cost_per_swap"], t("ch_cost", lang), t("ax_eur", lang),
                        lambda v: fmt_eur(v, lang), horizontal=True), use_container_width=True)

st.markdown(f"**{t('ch_swap_grid', lang)}**")
shift_grid = swaps.pivot_table(index="foa", columns="weekday", values="swaps", observed=False)
shift_grid.columns = [day[d] for d in shift_grid.columns]
shift_grid.index.name = None
# Show numbers as text so a day off can appear as "–" instead of "None".
shown = shift_grid.map(lambda v: "–" if pd.isna(v) else f"{v:.0f}")
lowest = shift_grid == shift_grid.min().min()  # True only in the lowest-shift cell
st.dataframe(
    shown.style.apply(  # shade the lowest shift of the week
        lambda _: lowest.replace({True: "background-color: #f3d9c6", False: ""}), axis=None
    ),
    use_container_width=True,
)
st.caption(t("foa_note", lang, salary=fmt_num(a.MONTHLY_GROSS_SALARY_EUR, lang)))


# ------------------------------------------------------------------ data quality
st.header(t("sec_quality", lang), divider="gray")
left, right = st.columns(2)
with left:
    if gap is not None:
        st.warning(
            f"**{t('dq_gap_title', lang)}**\n\n"
            + t("dq_gap", lang, day=day[gap["weekday"]], hour=f"{int(gap['hour']):02d}",
                value=int(gap["finished_rides"]), typical=fmt_num(gap["typical"], lang)),
            icon="⚠️",
        )
with right:
    st.warning(f"**{t('dq_dupes_title', lang)}**\n\n" + t("dq_dupes", lang, n=dupe_counts["vin"]), icon="⚠️")
    vin_dupes = dupes[dupes["duplicated_field"] == "vin"][["record_no", "qr", "vin", "license_plate"]]
    vin_dupes.columns = [t("col_record", lang), t("col_qr", lang), t("col_vin", lang), t("col_plate", lang)]
    st.dataframe(vin_dupes, use_container_width=True, hide_index=True)


# ------------------------------------------------------------------ method + footer
with st.expander(t("sec_method", lang)):
    st.markdown(t("method", lang, n_vehicles=len(vehicles),
                  salary=fmt_num(a.MONTHLY_GROSS_SALARY_EUR, lang)))

st.divider()
st.caption(f"{t('footer', lang)} · [{t('portfolio', lang)}]({PORTFOLIO_URL}?lang={lang})")
