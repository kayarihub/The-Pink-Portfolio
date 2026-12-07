import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

def dataset():
    rng=np.random.default_rng(42)
    products=[("Rose Lip Oil","Makeup",28,9),("Velvet Blush","Makeup",42,14),("Pearl Serum","Skincare",85,28),("Silk Cream","Skincare",68,21),("Rose No. 5","Fragrance",125,38),("Vanilla Muse","Fragrance",98,30),("Gloss Ritual","Haircare",36,12),("Silk Mask","Haircare",54,17)]
    rows=[]
    for t,month in enumerate(pd.date_range("2025-01-01",periods=24,freq="MS")):
        for product,category,price,cost in products:
            for segment,base in [("Loyal",90),("New",50),("Premium",65)]:
                units=max(1,int(base+t*2+15*np.sin(t*2*np.pi/12)+rng.normal(0,10)))
                rows.append([month,product,category,segment,price,cost,round(price*rng.uniform(.85,1.15),2),units,price*units,(price-cost)*units])
    return pd.DataFrame(rows,columns=["month","product","category","segment","price","cost","competitor","units","revenue","profit"])

def forecast(df):
    rows=[]
    for product,g in df.groupby("product"):
        y=g.groupby("month").units.sum().to_numpy()
        x=np.arange(len(y)).reshape(-1,1)
        m=LinearRegression().fit(x[:-3],y[:-3])
        mae=np.abs(m.predict(x[-3:])-y[-3:]).mean()
        m.fit(x,y)
        demand=max(0,round(m.predict([[len(y)]])[0]))
        stock=round(y[-1]*.8)
        order=max(0,int(np.ceil(demand*1.2))-stock)
        rows.append([product,demand,stock,order,round(mae,1),"Replenish" if order else "Monitor"])
    return pd.DataFrame(rows,columns=["Product","Next month units","Simulated stock","Suggested order","Holdout MAE","Action"])

if __name__=="__main__":
    dataset().to_csv("beauty_sales.csv",index=False)
