from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


@st.cache_data
def load_data() -> pd.DataFrame:
    """Load CSV once and cache for faster reruns."""
    data_file = Path(__file__).parent / "data" / "deals.csv"
    df = pd.read_csv(data_file)
    df["deal_value"] = pd.to_numeric(df["deal_value"], errors="coerce").fillna(0)
    return df


def main() -> None:
    st.set_page_config(page_title="Sales KPI Dashboard", layout="wide")
    st.title("Sales KPI Dashboard")
    st.caption("Week 1 mini project: Python + SQL + dashboard")

    df = load_data()

    region_filter = st.multiselect(
        "Filter by region",
        options=sorted(df["region"].unique()),
        default=sorted(df["region"].unique()),
    )
    status_filter = st.multiselect(
        "Filter by status",
        options=sorted(df["status"].unique()),
        default=sorted(df["status"].unique()),
    )

    filtered = df[df["region"].isin(region_filter) & df["status"].isin(status_filter)]

    total_deals = len(filtered)
    won = filtered[filtered["status"] == "won"]
    won_count = len(won)
    won_revenue = float(won["deal_value"].sum())
    win_rate = (won_count / total_deals * 100) if total_deals else 0.0
    avg_won_deal = (won_revenue / won_count) if won_count else 0.0

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Deals", total_deals)
    col2.metric("Won Deals", won_count)
    col3.metric("Win Rate", f"{win_rate:.1f}%")
    col4.metric("Won Revenue", f"EUR {won_revenue:,.0f}")
    st.metric("Average Won Deal", f"EUR {avg_won_deal:,.0f}")

    region_summary = (
        won.groupby("region", as_index=False)["deal_value"]
        .sum()
        .sort_values("deal_value", ascending=False)
    )
    owner_summary = (
        won.groupby("owner", as_index=False)["deal_value"]
        .sum()
        .sort_values("deal_value", ascending=False)
    )

    left, right = st.columns(2)
    with left:
        st.subheader("Won Revenue by Region")
        fig_region = px.bar(
            region_summary,
            x="region",
            y="deal_value",
            labels={"deal_value": "Won Revenue (EUR)", "region": "Region"},
        )
        st.plotly_chart(fig_region, use_container_width=True)

    with right:
        st.subheader("Won Revenue by Owner")
        fig_owner = px.bar(
            owner_summary,
            x="owner",
            y="deal_value",
            labels={"deal_value": "Won Revenue (EUR)", "owner": "Owner"},
        )
        st.plotly_chart(fig_owner, use_container_width=True)

    st.subheader("Filtered Data")
    st.dataframe(filtered, use_container_width=True)


if __name__ == "__main__":
    main()
