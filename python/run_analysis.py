from pathlib import Path
import numpy as np
import pandas as pd

OUT=Path("outputs"); OUT.mkdir(exist_ok=True)
rng=np.random.default_rng(41)
months=pd.date_range("2025-01-01",periods=12,freq="MS")
departments=["Sales","Marketing","Operations","Customer Success"]
rows=[]
for m in months:
  for d in departments:
    target=float(rng.uniform(80000,220000))
    actual=target*float(rng.normal(1.0,.13))
    cost=actual*float(rng.uniform(.55,.88))
    rows.append((m,d,round(target,2),round(actual,2),round(cost,2),
                 int(rng.integers(30,300))))
df=pd.DataFrame(rows,columns=["month","department","revenue_target","revenue_actual","operating_cost","transactions"])
df["profit"]=df.revenue_actual-df.operating_cost
df["profit_margin"]=df.profit/df.revenue_actual
df["revenue_variance"]=df.revenue_actual-df.revenue_target
df["revenue_attainment_pct"]=df.revenue_actual/df.revenue_target
df["status"]=np.where(df.revenue_attainment_pct>=1,"Target met","Below target")
df.to_csv(OUT/"department_kpis.csv",index=False)
executive=df.groupby("month",as_index=False).agg(
 revenue_target=("revenue_target","sum"), revenue_actual=("revenue_actual","sum"),
 profit=("profit","sum"), operating_cost=("operating_cost","sum"),
 transactions=("transactions","sum")
)
executive["revenue_variance"]=executive.revenue_actual-executive.revenue_target
executive["revenue_attainment_pct"]=executive.revenue_actual/executive.revenue_target
executive["profit_margin"]=executive.profit/executive.revenue_actual
executive.to_csv(OUT/"executive_monthly_kpis.csv",index=False)
dept=df.groupby("department",as_index=False).agg(
 target=("revenue_target","sum"),actual=("revenue_actual","sum"),
 profit=("profit","sum"),transactions=("transactions","sum"))
dept["attainment_pct"]=dept.actual/dept.target
dept.to_csv(OUT/"department_scorecard.csv",index=False)
print(executive.tail(3).to_string(index=False))
print("\\nDepartment scorecard:\\n",dept.to_string(index=False))
