import streamlit as st
import pandas as pd
import plotly.express as px
from model import dataset, forecast
st.set_page_config(page_title="The Pink Portfolio", page_icon="🎀", layout="wide")
st.markdown("""<style>.stApp {background:#fff5f8;color:#54243b} [data-testid="stMetric"] {background:#f6d5e2;padding:18px;border-radius:14px} h1,h2,h3 {color:#852d50!important}</style>""",unsafe_allow_html=True)
st.title("🎀 The Pink Portfolio")
st.caption("LUXURY BEAUTY INTELLIGENCE • SIMULATED RETAIL DATA")
df=dataset()
cats=st.sidebar.multiselect("Beauty category", sorted(df.category.unique()), default=sorted(df.category.unique()))
d=df[df.category.isin(cats)]
if d.empty: st.stop()
a,b,c=st.columns(3)
a.metric("Revenue",f"${d.revenue.sum():,.0f}")
b.metric("Gross margin",f"{100*d.profit.sum()/d.revenue.sum():.1f}%")
c.metric("Units sold",f"{d.units.sum():,}")
palette=["#852d50","#db91ad","#c35b89","#e9b7cb"]
monthly=d.groupby(["month","category"],as_index=False).revenue.sum()
st.plotly_chart(px.line(monthly,x="month",y="revenue",color="category",color_discrete_sequence=palette,title="Revenue trends"),use_container_width=True)
p=d.groupby(["product","category"],as_index=False).agg(revenue=("revenue","sum"),profit=("profit","sum"),price=("price","mean"),competitor=("competitor","mean"))
st.plotly_chart(px.bar(p.sort_values("profit"),x="profit",y="product",color="category",orientation="h",color_discrete_sequence=palette,title="Product profitability"),use_container_width=True)
p["price_gap_pct"]=100*(p.price/p.competitor-1)
st.subheader("Pricing intelligence")
st.dataframe(p,hide_index=True)
st.subheader("Demand forecast & replenishment")
f=forecast(d)
st.dataframe(f,hide_index=True)
st.caption("Forecast: linear regression on monthly units; holdout MAE reported. Inventory recommendations assume one month of demand plus 20% buffer.")
st.subheader("Customer segments")
st.plotly_chart(px.bar(d.groupby("segment",as_index=False).revenue.sum(),x="segment",y="revenue",color_discrete_sequence=palette),use_container_width=True)
st.download_button("Download filtered data",d.to_csv(index=False),"beauty_sales.csv","text/csv")
