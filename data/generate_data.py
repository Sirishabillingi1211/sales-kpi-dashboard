import pandas as pd
import numpy as np

np.random.seed(42)
n = 2000

regions     = ['North', 'South', 'East', 'West']
categories  = ['Electronics', 'Furniture', 'Clothing', 'Sports', 'Groceries']
segments    = ['Consumer', 'Corporate', 'Home Office']
salespeople = ['Alice Johnson', 'Bob Smith', 'Carol White', 'David Brown',
               'Eva Davis', 'Frank Miller', 'Grace Wilson', 'Henry Moore']
channels    = ['Online', 'Retail', 'Wholesale']

dates = pd.date_range(start='2023-01-01', end='2024-12-31', periods=n)

unit_price = np.round(np.random.uniform(10, 500, n), 2)
quantity   = np.random.randint(1, 50, n)
discount   = np.round(np.random.choice([0, 0.05, 0.10, 0.15, 0.20], n), 2)
revenue    = np.round(unit_price * quantity * (1 - discount), 2)
cost       = np.round(revenue * np.random.uniform(0.4, 0.7, n), 2)
profit     = np.round(revenue - cost, 2)

df = pd.DataFrame({
    'OrderID'    : [f'ORD-{1000+i}' for i in range(n)],
    'Date'       : dates,
    'Region'     : np.random.choice(regions, n),
    'Category'   : np.random.choice(categories, n),
    'Segment'    : np.random.choice(segments, n),
    'Salesperson': np.random.choice(salespeople, n),
    'Channel'    : np.random.choice(channels, n),
    'UnitPrice'  : unit_price,
    'Quantity'   : quantity,
    'Discount'   : discount,
    'Revenue'    : revenue,
    'Cost'       : cost,
    'Profit'     : profit,
})

df['Month']  = df['Date'].dt.month_name()
df['Quarter']= 'Q' + df['Date'].dt.quarter.astype(str)
df['Year']   = df['Date'].dt.year

df.to_csv('sales_data.csv', index=False)
print(f"Dataset saved: {df.shape}")
print(df.head(3))
