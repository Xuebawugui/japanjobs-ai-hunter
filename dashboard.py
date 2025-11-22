import pandas as pd
import sqlalchemy as sa
import streamlit as st

engine = sa.create_engine("sqlite:///jobs.db")
df = pd.read_sql("select source, title, company, location, salary_min, salary_max, currency, created_at from jobs", engine)

st.set_page_config(page_title="JapanJobs AI Hunter", layout="wide")
st.title("JapanJobs AI Hunter")

st.subheader("Latest Jobs")
st.dataframe(df.tail(50), use_container_width=True)

if not df.empty:
    st.subheader("Salary Trends")
    df2 = df[df["currency"] == "JPY"].copy()
    df2["avg_salary"] = (df2["salary_min"].fillna(0) + df2["salary_max"].fillna(0)) / 2
    st.line_chart(df2.set_index("created_at")["avg_salary"])

st.caption("Use the API to upload resume and get top matches: POST /resume, GET /matches")