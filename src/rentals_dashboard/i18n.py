"""All the words on the dashboard, in English (en) and Polish (pl).

"i18n" is programmer shorthand for "internationalisation": the letters between
the i and the n of that long word number 18.

How it works: the app asks for a text by its KEY, e.g. t("title"), and gets
the version for the language picked. Text with {curly_brackets} has numbers
filled in at run time, so the numbers are never typed by hand.
"""

TEXTS: dict[str, dict[str, str]] = {
    # ---------------------------------------------------------- header
    "page_title": {"en": "Rentals Operations Dashboard", "pl": "Dashboard operacyjny wynajmu"},
    "title": {
        "en": "Micromobility Rentals: Operations Analysis",
        "pl": "Wynajem mikromobilności: analiza operacyjna",
    },
    "subtitle": {
        "en": "One week of e-scooter rental data: demand, revenue, field team productivity and data quality.",
        "pl": "Jeden tydzień danych z wypożyczalni hulajnóg elektrycznych: popyt, przychód, wydajność zespołu terenowego i jakość danych.",
    },
    "context_note": {
        "en": "Based on a take-home analytics exercise from a recruitment process, first solved in Excel and rebuilt here in Python. Company name removed; vehicle identifiers anonymised.",
        "pl": "Na podstawie zadania analitycznego z procesu rekrutacji, najpierw rozwiązanego w Excelu, a tu odtworzonego w Pythonie. Bez nazwy firmy; identyfikatory pojazdów zanonimizowane.",
    },
    "language": {"en": "Language", "pl": "Język"},
    # ---------------------------------------------------------- KPI tiles
    "kpi_rides": {"en": "Finished rides", "pl": "Zakończone przejazdy"},
    "kpi_rides_help": {"en": "full week", "pl": "cały tydzień"},
    "kpi_busiest": {"en": "Busiest day", "pl": "Najmocniejszy dzień"},
    "kpi_quietest": {"en": "Quietest day", "pl": "Najsłabszy dzień"},
    "kpi_gmv": {"en": "Weekly GMV", "pl": "GMV tygodniowo"},
    "kpi_gmv_help": {"en": "after 5% promo discount", "pl": "po 5% rabacie promocyjnym"},
    "kpi_gmv_ride": {"en": "GMV per ride", "pl": "GMV na przejazd"},
    "kpi_gmv_ride_help": {"en": "blended average", "pl": "średnia ważona"},
    "kpi_swaps": {"en": "Battery swaps", "pl": "Wymiany baterii"},
    "kpi_swaps_help": {"en": "{people} FOAs, {shifts} shifts", "pl": "{people} FOA, {shifts} zmian"},
    "kpi_top": {"en": "Top performer", "pl": "Najlepszy wynik"},
    "kpi_cost": {"en": "Cost per swap", "pl": "Koszt wymiany"},
    "kpi_cost_help": {"en": "team average, gross salary", "pl": "średnia zespołu, pensja brutto"},
    "kpi_low_shift": {"en": "Lowest shift", "pl": "Najsłabsza zmiana"},
    "kpi_low_shift_help": {"en": "vs {avg} team average", "pl": "przy średniej zespołu {avg}"},
    "kpi_dupes": {"en": "Duplicate VINs", "pl": "Zduplikowane VIN"},
    "kpi_dupes_help": {"en": "of {n} vehicle records", "pl": "na {n} rekordów pojazdów"},
    "rides_unit": {"en": "{n} rides", "pl": "{n} przejazdów"},
    "swaps_unit": {"en": "{n} swaps", "pl": "{n} wymian"},
    # ---------------------------------------------------------- sections
    "sec_insights": {"en": "What the data says", "pl": "Co mówią dane"},
    "sec_demand": {"en": "Demand: when people ride", "pl": "Popyt: kiedy ludzie jeżdżą"},
    "sec_revenue": {"en": "Revenue (GMV)", "pl": "Przychód (GMV)"},
    "sec_team": {"en": "Field team: battery swaps", "pl": "Zespół terenowy: wymiany baterii"},
    "sec_quality": {"en": "Data quality checks", "pl": "Kontrola jakości danych"},
    "sec_method": {"en": "Data, method and assumptions", "pl": "Dane, metoda i założenia"},
    # ---------------------------------------------------------- charts
    "ch_heatmap": {
        "en": "Finished rides by hour and weekday",
        "pl": "Zakończone przejazdy według godziny i dnia tygodnia",
    },
    "ch_heatmap_note": {
        "en": "Darker = more rides. The outlined cell is the quietest hour of the week; the dashed one is a suspected data gap.",
        "pl": "Ciemniej = więcej przejazdów. Obrysowana komórka to najspokojniejsza godzina tygodnia; przerywana linia oznacza podejrzaną lukę w danych.",
    },
    "ch_by_day": {"en": "Finished rides per day", "pl": "Zakończone przejazdy dziennie"},
    "ch_profile": {
        "en": "Average rides per hour: weekday vs weekend",
        "pl": "Średnia liczba przejazdów na godzinę: dzień roboczy vs weekend",
    },
    "ch_gmv": {"en": "GMV per day (EUR)", "pl": "GMV dziennie (EUR)"},
    "ch_gmv_ride": {"en": "GMV per ride (EUR)", "pl": "GMV na przejazd (EUR)"},
    "gmv_note": {
        "en": "GMV = (rides × unlock fee + rides × minutes × price per minute + pause and reservation minutes × their rates) × (1 − promo discount). The GMV inputs come from their own dataset ({rides} rides), separate from the hourly ride data above, so the two totals are not directly comparable.",
        "pl": "GMV = (przejazdy × opłata za odblokowanie + przejazdy × minuty × cena za minutę + minuty pauzy i rezerwacji × ich stawki) × (1 − rabat). Dane do GMV pochodzą z osobnego zestawu ({rides} przejazdów), innego niż godzinowe dane powyżej, więc sumy nie są bezpośrednio porównywalne.",
    },
    "ch_swaps": {"en": "Weekly battery swaps per FOA", "pl": "Tygodniowe wymiany baterii na osobę (FOA)"},
    "ch_cost": {"en": "Salary cost per swap (EUR)", "pl": "Koszt wynagrodzenia na wymianę (EUR)"},
    "ch_swap_grid": {"en": "Swaps per shift", "pl": "Wymiany na zmianę"},
    "foa_note": {
        "en": "FOA = Fleet Operations Assistant: team members who swap batteries, collect broken scooters and deploy scooters on the street. Cost per swap = monthly gross salary EUR {salary} ÷ (weekly swaps × 4 weeks). A dash (–) is a day off.",
        "pl": "FOA = Fleet Operations Assistant: osoby, które wymieniają baterie, zbierają uszkodzone hulajnogi i rozstawiają je w mieście. Koszt wymiany = miesięczna pensja brutto {salary} EUR ÷ (wymiany tygodniowo × 4 tygodnie). Kreska (–) oznacza dzień wolny.",
    },
    "ax_hour": {"en": "Hour of day", "pl": "Godzina"},
    "ax_rides": {"en": "Finished rides", "pl": "Zakończone przejazdy"},
    "ax_avg_rides": {"en": "Average rides", "pl": "Średnia liczba przejazdów"},
    "ax_eur": {"en": "EUR", "pl": "EUR"},
    "ax_swaps": {"en": "Swaps", "pl": "Wymiany"},
    "weekday": {"en": "Weekday (Mon–Fri)", "pl": "Dzień roboczy (pn–pt)"},
    "weekend": {"en": "Weekend (Sat–Sun)", "pl": "Weekend (sb–nd)"},
    "show_table": {"en": "Show as table", "pl": "Pokaż jako tabelę"},
    # ---------------------------------------------------------- scenario planner
    "sec_scenario": {"en": "Scenario planner: what if?", "pl": "Symulacja: co jeśli?"},
    "sc_intro": {
        "en": "Move the sliders to test a decision before making it. Everything else stays as in the actual week.",
        "pl": "Przesuń suwaki, aby sprawdzić decyzję przed jej podjęciem. Wszystko inne zostaje jak w rzeczywistym tygodniu.",
    },
    "sc_pricing": {"en": "Pricing", "pl": "Cennik"},
    "sc_unlock": {"en": "Unlock fee (EUR)", "pl": "Opłata za odblokowanie (EUR)"},
    "sc_minute": {"en": "Price per minute (EUR)", "pl": "Cena za minutę (EUR)"},
    "sc_promo": {"en": "Promo discount (%)", "pl": "Rabat promocyjny (%)"},
    "sc_gmv": {"en": "Weekly GMV in this scenario", "pl": "GMV tygodniowo w tym scenariuszu"},
    "sc_vs_actual": {"en": "vs actual", "pl": "vs rzeczywistość"},
    "sc_actual": {"en": "Actual", "pl": "Rzeczywiste"},
    "sc_scenario": {"en": "Scenario", "pl": "Scenariusz"},
    "sc_chart": {"en": "GMV per day: actual vs scenario (EUR)", "pl": "GMV dziennie: rzeczywiste vs scenariusz (EUR)"},
    "sc_pricing_note": {
        "en": "Assumes the number and length of rides do not change. In reality, higher prices usually mean fewer rides, so treat a price rise as a best case.",
        "pl": "Zakłada, że liczba i długość przejazdów się nie zmieniają. W rzeczywistości wyższe ceny zwykle oznaczają mniej przejazdów, więc podwyżkę traktuj jako najlepszy możliwy wynik.",
    },
    "sc_team": {"en": "Field team productivity", "pl": "Wydajność zespołu terenowego"},
    "sc_avg": {"en": "Average swaps per shift (whole team)", "pl": "Średnia liczba wymian na zmianę (cały zespół)"},
    "sc_cost": {"en": "Cost per swap in this scenario", "pl": "Koszt wymiany w tym scenariuszu"},
    "sc_monthly": {"en": "Swaps per month", "pl": "Wymiany miesięcznie"},
    "sc_team_note": {
        "en": "Same {people} people, same {shifts} shifts a week, same salary. Today the team averages {current} swaps per shift. If everyone matched the best performer ({best}), cost per swap would drop to {best_cost}.",
        "pl": "Te same {people} osób, te same {shifts} zmian w tygodniu, ta sama pensja. Obecnie zespół ma średnio {current} wymian na zmianę. Gdyby wszyscy osiągali wynik najlepszej osoby ({best}), koszt wymiany spadłby do {best_cost}.",
    },
    # ---------------------------------------------------------- data quality
    "dq_gap_title": {"en": "Suspected capture gap", "pl": "Podejrzana luka w danych"},
    "dq_gap": {
        "en": "{day} {hour}:00 records only {value} rides, while the same hour on other weekdays typically has {typical}. This is almost certainly missing data, not a real drop in demand. Check it before trusting the daily totals.",
        "pl": "{day} o {hour}:00 ma tylko {value} przejazdów, a ta sama godzina w inne dni robocze zwykle ma ok. {typical}. To prawie na pewno brak danych, a nie spadek popytu. Warto to sprawdzić przed zaufaniem sumom dziennym.",
    },
    "dq_dupes_title": {"en": "Duplicate vehicles in the fleet register", "pl": "Zduplikowane pojazdy w rejestrze floty"},
    "dq_dupes": {
        "en": "{n} VINs each appear on two records. Their QR codes and licence plates are all different, so the same chassis was registered twice under different identifiers. That inflates the fleet count, and swaps or repairs can be logged against the wrong record.",
        "pl": "{n} numery VIN występują w dwóch rekordach. Ich kody QR i tablice są różne, więc ta sama rama została zarejestrowana dwa razy pod innymi identyfikatorami. To zawyża liczebność floty, a wymiany czy naprawy mogą trafić do złego rekordu.",
    },
    "col_record": {"en": "Record no.", "pl": "Nr rekordu"},
    "col_qr": {"en": "QR code", "pl": "Kod QR"},
    "col_vin": {"en": "VIN", "pl": "VIN"},
    "col_plate": {"en": "Licence plate", "pl": "Tablica rej."},
    # ---------------------------------------------------------- insights
    "ins1_t": {"en": "Demand peaks on {busiest} and is lowest on {quietest}.", "pl": "Popyt jest najwyższy {busiest_pl}, a najniższy {quietest_pl}."},
    "ins1": {
        "en": "{busiest_n} finished rides on {busiest} against {quietest_n} on {quietest}: a {spread} difference. Fleet availability and FOA shift cover should follow that curve rather than stay flat across the week.",
        "pl": "{busiest_n} zakończonych przejazdów {busiest_pl} wobec {quietest_n} {quietest_pl}, czyli różnica {spread}. Dostępność floty i obsada zmian FOA powinny podążać za tą krzywą, a nie być równe przez cały tydzień.",
    },
    "ins2_t": {"en": "Weekdays have two peaks; weekends are afternoon-heavy.", "pl": "Dni robocze mają dwa szczyty, a weekendy są popołudniowe."},
    "ins2": {
        "en": "Monday to Friday spike at 08:00 and again 17:00–19:00, the classic commuter pattern. Saturday and Sunday skip the morning peak and stay busy from 10:00 to 21:00, with much stronger late-night use.",
        "pl": "Od poniedziałku do piątku skok o 8:00 i ponownie 17:00–19:00, czyli typowy wzorzec dojazdów do pracy. Sobota i niedziela nie mają porannego szczytu i są ruchliwe od 10:00 do 21:00, z dużo większym ruchem nocnym.",
    },
    "ins3_t": {"en": "02:00–05:00 is the service window.", "pl": "02:00–05:00 to okno serwisowe."},
    "ins3": {
        "en": "{low_slots} tie for the quietest hour of the week with just {low_n} rides. That is the natural time for battery swaps, rebalancing and collections, because it costs almost no revenue.",
        "pl": "{low_slots_pl} to najspokojniejsze godziny tygodnia, tylko {low_n} przejazdy. To naturalny czas na wymianę baterii, przestawianie i zbieranie hulajnóg, bo prawie nie kosztuje przychodu.",
    },
    "ins4_t": {"en": "Revenue peaks on {gmv_top}, not on the busiest day.", "pl": "Przychód jest najwyższy {gmv_top_pl}, a nie w najbardziej ruchliwy dzień."},
    "ins4": {
        "en": "{gmv_top}'s longer rides ({gmv_top_min} min on average) lift GMV per ride to {gmv_top_ride} and daily GMV to {gmv_top_val}. Volume and value do not peak on the same day, so pricing and promotions should look at both.",
        "pl": "Dłuższe przejazdy {gmv_top_pl} (średnio {gmv_top_min} min) podnoszą GMV na przejazd do {gmv_top_ride}, a dzienne GMV do {gmv_top_val}. Liczba przejazdów i ich wartość nie osiągają szczytu tego samego dnia, więc ceny i promocje powinny uwzględniać oba wskaźniki.",
    },
    "ins5_t": {"en": "Swap productivity varies by {gap} across the team.", "pl": "Wydajność wymian różni się w zespole o {gap}."},
    "ins5": {
        "en": "{best} averages {best_avg} swaps per shift at {best_cost} each; {worst} averages {worst_avg} at {worst_cost}, on the same salary. Check route density and shift conditions before treating this as a performance gap.",
        "pl": "{best} ma średnio {best_avg} wymian na zmianę po {best_cost}; {worst} ma średnio {worst_avg} po {worst_cost}, przy tej samej pensji. Zanim uznamy to za różnicę w wydajności, warto sprawdzić gęstość tras i warunki zmian.",
    },
    "ins6_t": {"en": "Two data quality issues to fix before trusting the totals.", "pl": "Dwa problemy z jakością danych do naprawy przed zaufaniem sumom."},
    "ins6": {
        "en": "A likely capture gap on {gap_day} {gap_hour}:00, and {dupes} VINs registered twice in the fleet register (details below).",
        "pl": "Prawdopodobna luka w danych {gap_day_pl} o {gap_hour}:00 oraz {dupes} numery VIN zarejestrowane dwukrotnie w rejestrze floty (szczegóły niżej).",
    },
    # ---------------------------------------------------------- method
    "method": {
        "en": """
- **Source:** an Excel workbook with one week of data (hourly finished rides, daily GMV inputs, battery swaps for 6 field team members, fleet register of {n_vehicles} records).
- **Pipeline:** `scripts/extract_data.py` reads the workbook once and writes tidy CSV files; `analysis.py` does every calculation; `app.py` only displays results.
- **Checked against Excel:** automated tests confirm every headline number matches the original workbook.
- **Assumptions:** one month = 4 working weeks; one shift = 8 hours; monthly gross salary EUR {salary} per FOA; an empty swap cell = day off.
- **Anomaly rule:** a weekday hour is flagged when it is below 25% of the median of the same hour on the other weekdays.
- **Scenario planner:** ride numbers and lengths stay as in the actual week (no price elasticity), so a price rise is a best case. Team scenarios keep the same people, shifts and salary.
- **Privacy:** company name removed; QR codes, VINs and licence plates replaced with made-up codes (duplicates preserved).
""",
        "pl": """
- **Źródło:** skoroszyt Excel z danymi z jednego tygodnia (przejazdy godzinowe, dane dzienne do GMV, wymiany baterii 6 osób z zespołu terenowego, rejestr floty z {n_vehicles} rekordami).
- **Przepływ danych:** `scripts/extract_data.py` jednorazowo czyta skoroszyt i zapisuje uporządkowane pliki CSV; `analysis.py` wykonuje wszystkie obliczenia; `app.py` tylko wyświetla wyniki.
- **Sprawdzone z Excelem:** automatyczne testy potwierdzają, że każda kluczowa liczba zgadza się z oryginalnym skoroszytem.
- **Założenia:** miesiąc = 4 tygodnie pracy; zmiana = 8 godzin; miesięczna pensja brutto {salary} EUR na osobę; pusta komórka wymian = dzień wolny.
- **Reguła anomalii:** godzina w dzień roboczy jest oznaczana, gdy ma mniej niż 25% mediany tej samej godziny w pozostałe dni robocze.
- **Symulacja:** liczba i długość przejazdów zostają jak w rzeczywistym tygodniu (bez elastyczności cenowej), więc podwyżka to najlepszy możliwy wynik. Scenariusze zespołu zakładają te same osoby, zmiany i pensje.
- **Prywatność:** usunięta nazwa firmy; kody QR, VIN i tablice zastąpione wymyślonymi kodami (duplikaty zachowane).
""",
    },
    "footer": {
        "en": "Built by Monika Sosnowska with Python, pandas, Plotly and Streamlit.",
        "pl": "Autorka: Monika Sosnowska. Zbudowane w Pythonie (pandas, Plotly, Streamlit).",
    },
    "portfolio": {"en": "Portfolio", "pl": "Portfolio"},
}

# Day names. Polish insight sentences need the "in/on <day>" form (locative case,
# "w piątek"), so there is a separate table for that.
WEEKDAY_NAMES = {
    "en": {d: d for d in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]},
    "pl": {
        "Monday": "Poniedziałek", "Tuesday": "Wtorek", "Wednesday": "Środa", "Thursday": "Czwartek",
        "Friday": "Piątek", "Saturday": "Sobota", "Sunday": "Niedziela",
    },
}
WEEKDAY_SHORT = {
    "en": {d: d[:3] for d in WEEKDAY_NAMES["en"]},
    "pl": {
        "Monday": "Pn", "Tuesday": "Wt", "Wednesday": "Śr", "Thursday": "Czw",
        "Friday": "Pt", "Saturday": "Sb", "Sunday": "Nd",
    },
}
WEEKDAY_PL_LOCATIVE = {  # "on Friday" -> "w piątek"; note "WE wtorek"
    "Monday": "w poniedziałek", "Tuesday": "we wtorek", "Wednesday": "w środę", "Thursday": "w czwartek",
    "Friday": "w piątek", "Saturday": "w sobotę", "Sunday": "w niedzielę",
}


def t(key: str, lang: str, **values) -> str:
    """Return the text for `key` in `lang`, with any {placeholders} filled in."""
    return TEXTS[key][lang].format(**values)


# ---------------------------------------------------------- number formats
# English writes 24,853.51 - Polish writes 24 853,51. These helpers handle that.
def fmt_num(value: float, lang: str, decimals: int = 0) -> str:
    text = f"{value:,.{decimals}f}"  # English style first: 24,853.51
    if lang == "pl":
        # swap separators: thousands -> (non-breaking) space, decimal point -> comma
        text = text.replace(",", " ").replace(".", ",")
    return text


def fmt_eur(value: float, lang: str, decimals: int = 2) -> str:
    number = fmt_num(value, lang, decimals)
    return f"€{number}" if lang == "en" else f"{number} €"


def fmt_pct(value: float, lang: str) -> str:
    return f"{fmt_num(value * 100, lang)}%" if lang == "en" else f"{fmt_num(value * 100, lang)} %"
