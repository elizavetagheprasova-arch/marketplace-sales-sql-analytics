# Power BI implementation guide (not a PBIX)
Import clients, products, orders, inventory and expenses CSVs. Create a unique month dimension (all 48 months, date key first day). Relate dimensions to facts 1:* using single direction; clients -> orders and expenses, products -> orders and inventory, Month -> orders, inventory and expenses via first_month. Keep experiments isolated from date filters. Do not join fact tables directly. Inventory is a monthly snapshot; expenses have one acquisition record per client.

```dax
Revenue = SUM(orders[revenue])
Gross Profit = [Revenue] - SUM(orders[cogs])
Contribution = SUM(orders[contribution])
Active Clients = DISTINCTCOUNT(orders[client_id])
Orders Count = DISTINCTCOUNT(orders[order_id])
AOV = DIVIDE([Revenue], [Orders Count])
Frequency = DIVIDE([Orders Count], [Active Clients])
CAC = DIVIDE(SUM(expenses[acquisition_cost]), DISTINCTCOUNT(expenses[client_id]))
Average Stock Value = AVERAGEX(VALUES('Month'[month]), CALCULATE(SUM(inventory[avg_stock_value])))
GMROI = DIVIDE([Gross Profit], [Average Stock Value])
Experiment Conversion = AVERAGE(experiments[converted])
Experiment Contribution = AVERAGE(experiments[contribution])
```
Use comparable 12-month windows for GMROI; do not sum monthly stock snapshots. Native PBIX not included.
