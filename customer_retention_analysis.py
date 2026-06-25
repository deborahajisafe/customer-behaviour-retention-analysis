#!/usr/bin/env python
# coding: utf-8

# In[5]:


import pandas as pd
import matplotlib.pyplot as plt


# In[6]:


df = pd.read_excel(r"C:\Users\USER\Documents\MY PERSONAL LEARNING\MY PORTFOLIO PROJECTS\CUSTOMER BEHAVIOUR & RETENTION ANALYSIS\Online Retail Data.xlsx")


# In[7]:


print(df.shape)
df.head()
df.dtypes


# In[8]:


df.isnull().sum()


# In[9]:


# Drop rows with missing CustomerID — cannot analyze customer behavior without it
df = df.dropna(subset=['CustomerID'])

# Drop rows with missing Description (small number, safe to remove)
df = df.dropna(subset=['Description'])

# Confirm new shape
print(df.shape)


# In[10]:


# Check how many invoices are cancellations
cancelled = df[df['InvoiceNo'].astype(str).str.startswith('C')]
print(f"Number of cancelled order line items: {len(cancelled)}")
print(f"Percentage of total: {len(cancelled)/len(df)*100:.2f}%")


# In[11]:


cancelled.head()


# In[12]:


# Remove cancelled orders (InvoiceNo starting with 'C')
df = df[~df['InvoiceNo'].astype(str).str.startswith('C')]

print(df.shape)


# In[13]:


# Check for negative quantities outside of cancellations
print("Negative quantities:", (df['Quantity'] < 0).sum())

# Check for zero or negative unit prices
print("Zero or negative prices:", (df['UnitPrice'] <= 0).sum())


# In[14]:


df[df['UnitPrice'] <= 0].head(10)


# In[15]:


# Remove zero-price rows (free items / promotional gifts)
df = df[df['UnitPrice'] > 0]

print(df.shape)


# In[16]:


df['TotalPrice'] = df['Quantity'] * df['UnitPrice']
df['TotalPrice'].describe()


# In[17]:


# Check highest value transaction
df[df['TotalPrice'] == df['TotalPrice'].max()]


# In[18]:


# Check the very low value transaction:
df[df['TotalPrice'] < 0.01]


# In[19]:


# Check unique non-numeric stock codes that might be admin entries, not real products
df['StockCode'].astype(str).str.upper().value_counts().head(20)


# In[20]:


# Find stock codes that are NOT primarily numeric (likely admin/non-product entries)
non_product = df[~df['StockCode'].astype(str).str[0].str.isdigit()]
non_product['StockCode'].value_counts()


# In[21]:


# Define the list of non-product codes to remove
non_product_codes = ['POST', 'M', 'C2', 'DOT', 'BANK CHARGES', 'PADS', 'D']

# Remove rows with these stock codes
df = df[~df['StockCode'].astype(str).str.upper().isin(non_product_codes)]

print(df.shape)


# In[22]:


# Check for exact duplicate rows
print(f"Duplicate rows: {df.duplicated().sum()}")


# In[23]:


df[df.duplicated()].head(10)


# In[24]:


df = df.drop_duplicates()
print(df.shape)


# In[25]:


# Find the most recent date in the dataset
print(df['InvoiceDate'].max())


# In[26]:


import datetime as dt

snapshot_date = df['InvoiceDate'].max() + dt.timedelta(days=1)
print(snapshot_date)


# In[27]:


# Calculate RFM for Every Customer
# R- Recency(Calculated as: days since their last purchase)
# F - Frequency(Calculated as: total number of separate orders/invoices they've placed)
# M - Monetary(Calculated as: sum of TotalPrice across all their orders)
rfm = df.groupby('CustomerID').agg({
    'InvoiceDate': lambda x: (snapshot_date - x.max()).days,   # Recency
    'InvoiceNo': 'nunique',                                     # Frequency
    'TotalPrice': 'sum'                                         # Monetary
})

rfm.rename(columns={
    'InvoiceDate': 'Recency',
    'InvoiceNo': 'Frequency',
    'TotalPrice': 'Monetary'
}, inplace=True)

print(rfm.shape)
rfm.head()


# In[28]:


# Recency: LOWER is better, so we reverse the labels (5 = most recent)
rfm['R_Score'] = pd.qcut(rfm['Recency'], 5, labels=[5, 4, 3, 2, 1])

# Frequency: HIGHER is better
rfm['F_Score'] = pd.qcut(rfm['Frequency'].rank(method='first'), 5, labels=[1, 2, 3, 4, 5])

# Monetary: HIGHER is better
rfm['M_Score'] = pd.qcut(rfm['Monetary'], 5, labels=[1, 2, 3, 4, 5])

rfm.head()


# In[29]:


# Convert CustomerID to integer now that nulls are removed
df['CustomerID'] = df['CustomerID'].astype(int)


# In[30]:


rfm.index = rfm.index.astype(int)
rfm.head()


# In[31]:


# Combine Into a Single RFM Segment
# Combine scores into a single string, e.g. "551"
rfm['RFM_Segment'] = rfm['R_Score'].astype(str) + rfm['F_Score'].astype(str) + rfm['M_Score'].astype(str)

# Also create a simple total score (sum of all 3)
rfm['RFM_Score'] = rfm[['R_Score', 'F_Score', 'M_Score']].astype(int).sum(axis=1)

rfm.head()


# In[32]:


# Map Scores into Business Segments
def segment_customer(score):
    if score >= 13:
        return 'Champions'
    elif score >= 10:
        return 'Loyal Customers'
    elif score >= 7:
        return 'Potential Loyalists'
    elif score >= 5:
        return 'At Risk'
    else:
        return 'Lost'

rfm['Segment'] = rfm['RFM_Score'].apply(segment_customer)

rfm.head(10)


# In[33]:


# Count Customers Per Segment
segment_counts = rfm['Segment'].value_counts()
print(segment_counts)

# Also as percentages
print((segment_counts / len(rfm) * 100).round(2))


# In[34]:


segment_summary = rfm.groupby('Segment').agg({
    'Recency': 'mean',
    'Frequency': 'mean',
    'Monetary': 'mean',
    'Segment': 'count'
}).rename(columns={'Segment': 'Customer_Count'}).sort_values('Monetary', ascending=False)

print(segment_summary)


# In[35]:


# calculate the total revenue contribution of each segment
segment_summary['Total_Revenue'] = segment_summary['Monetary'] * segment_summary['Customer_Count']
segment_summary['Revenue_Pct'] = (segment_summary['Total_Revenue'] / segment_summary['Total_Revenue'].sum() * 100).round(2)

print(segment_summary[['Customer_Count', 'Total_Revenue', 'Revenue_Pct']])


# In[36]:


# Data Visualization
import matplotlib.ticker as mticker

colors = {
    'Champions': '#70AD47',
    'Loyal Customers': '#2E75B6',
    'Potential Loyalists': '#FFC000',
    'At Risk': '#E97132',
    'Lost': '#C00000'
}

sorted_summary = segment_summary['Total_Revenue'].sort_values()
bar_colors = [colors[seg] for seg in sorted_summary.index]

fig, ax = plt.subplots(figsize=(9,5))
ax.barh(sorted_summary.index, sorted_summary.values, color=bar_colors)

ax.set_title('Total Revenue by Customer Segment', fontweight='bold', fontsize=13)
ax.set_xlabel('Revenue (£)')

# Format x-axis as £ with commas, no scientific notation
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'£{x:,.0f}'))

# Add value labels at the end of each bar
for i, v in enumerate(sorted_summary.values):
    ax.text(v + 50000, i, f'£{v:,.0f}', va='center', fontsize=9)

plt.tight_layout()
plt.show()


# In[70]:


# Export cleaned transactional data
df.to_csv(
    r"C:\Users\USER\Documents\MY PERSONAL LEARNING\MY PORTFOLIO PROJECTS\CUSTOMER BEHAVIOUR & RETENTION ANALYSIS\online_retail_cleaned.csv",
    index=False
)

# Export RFM table
rfm_export = rfm.reset_index()
rfm_export.to_csv(
    r"C:\Users\USER\Documents\MY PERSONAL LEARNING\MY PORTFOLIO PROJECTS\CUSTOMER BEHAVIOUR & RETENTION ANALYSIS\customer_rfm.csv",
    index=False
)

print("Both files exported successfully!")


# In[ ]:




