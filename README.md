# Sales KPI Automation (Week 1)

Small portfolio project to practice Python/SQL writing and basic dashboarding for analyst interviews.

## Project structure

- `main.py` - command-line KPI summary script
- `dashboard.py` - Streamlit dashboard for quick KPI exploration
- `data/deals.csv` - sample CRM-style deals dataset
- `sql/kpi_queries.sql` - SQL practice queries
- `requirements.txt` - Python dependencies

## KPIs included

- Total deals
- Won deals
- Win rate
- Won revenue
- Average won deal size
- Won revenue by region and owner

## Run locally

```bash
cd "/Users/sanketjoshi/python-projects/hello-cursor/Sales KPI automation"
python3 main.py
```

## Run dashboard

```bash
cd "/Users/sanketjoshi/python-projects/hello-cursor/Sales KPI automation"
python3 -m pip install -r requirements.txt
streamlit run dashboard.py
```

## GitHub upload checklist

1. Confirm `main.py` runs without errors.
2. Confirm `streamlit run dashboard.py` opens in browser.
3. Add one screenshot of the dashboard in repo root (optional but recommended).
4. Commit with a clear message (example: `add week1 sales kpi dashboard`).
