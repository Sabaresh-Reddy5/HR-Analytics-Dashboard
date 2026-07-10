import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="HR Analytics Dashboard", layout="wide")

st.markdown("""
<style>

/* Main App Background */
.stApp{
    background: linear-gradient(135deg,#0f172a,#1e293b,#111827);
    background-attachment: fixed;
}

/* Sidebar */
section[data-testid="stSidebar"]{
    background: linear-gradient(180deg,#1e3a8a,#312e81,#111827);
}

/* KPI Cards */
[data-testid="stMetric"]{
    background: linear-gradient(135deg,#2563eb,#4f46e5);
    padding:20px;
    border-radius:18px;
    color:white;
    box-shadow:0px 8px 25px rgba(0,0,0,.35);
}

[data-testid="stMetricLabel"]{
    color:white;
    font-size:17px;
    font-weight:bold;
}

[data-testid="stMetricValue"]{
    color:white;
    font-size:35px;
    font-weight:bold;
}

/* Chart Containers */
div[data-testid="stPlotlyChart"]{
    background:linear-gradient(135deg,#1f2937,#111827);
    border-radius:18px;
    padding:15px;
    box-shadow:0px 8px 20px rgba(0,0,0,.45);
}

/* Dataframe */
div[data-testid="stDataFrame"]{
    background:#1f2937;
    border-radius:15px;
}

/* Buttons */
.stButton>button{
    background:linear-gradient(90deg,#2563eb,#7c3aed);
    color:white;
    border:none;
    border-radius:10px;
    font-weight:bold;
}

h1,h2,h3{
    color:white;
}

label{
    color:white !important;
}

</style>
""",unsafe_allow_html=True)

@st.cache_data
def load_data():
    return pd.read_csv("HR_Analytics.csv")

df=load_data()

st.title("HR Analytics Dashboard")

st.sidebar.header("Filters")
dept=st.sidebar.multiselect("Department", sorted(df["Department"].dropna().unique()))
if dept:
    df=df[df["Department"].isin(dept)]

c1,c2,c3,c4=st.columns(4)
c1.metric("Employees", len(df))
attr=df[df["Attrition"].astype(str).str.lower()=="yes"]
c2.metric("Attrition", len(attr))
c3.metric("Attrition Rate", f"{len(attr)/len(df)*100:.1f}%")
c4.metric("Avg Age", f"{df['Age'].mean():.1f}")

col1,col2=st.columns(2)
with col1:
    fig = px.bar(
    df.groupby("Department",as_index=False)["EmployeeNumber"].count(),
    x="Department",
    y="EmployeeNumber",
    color="EmployeeNumber",
    color_continuous_scale=["#38bdf8","#2563eb","#7c3aed"],
    title="Employees by Department"
)

fig.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font_color="white",
    title_font_size=22
)

st.plotly_chart(fig,use_container_width=True)
with col2:
    fig = px.pie(
    df,
    names="Attrition",
    color="Attrition",
    color_discrete_sequence=["#22c55e","#ef4444"]
)

fig.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font_color="white"
)

st.plotly_chart(fig,use_container_width=True)

col3, col4 = st.columns(2)

with col3:
    fig = px.histogram(
    df,
    x="Age",
    color="Attrition",
    color_discrete_sequence=["#38bdf8","#f43f5e"]
)

fig.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font_color="white"
)

st.plotly_chart(fig,use_container_width=True)
with col4:
    fig = px.box(
    df,
    x="Department",
    y="MonthlyIncome",
    color="Department",
    color_discrete_sequence=px.colors.qualitative.Bold
)

fig.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font_color="white"
)

st.plotly_chart(fig,use_container_width=True)

st.subheader("Employee Data")
st.dataframe(df,use_container_width=True)
st.download_button("Download Filtered CSV",df.to_csv(index=False),"filtered_hr.csv","text/csv")
