import pandas as pd
import numpy as np
import datetime as dt
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
def load_data(filepath):
    return pd.read_csv(filepath)

# Calculate RFM metrics
def calculate_rfm(df, customer_id, date_col, amount_col):
    snapshot_date = df[date_col].max() + dt.timedelta(days=1)

    rfm = df.groupby(customer_id).agg({
        date_col: lambda x: (snapshot_date - x.max()).days,
        customer_id: 'count',
        amount_col: 'sum'
    })

    rfm.columns = ['Recency', 'Frequency', 'Monetary']
    return rfm

# Assign RFM scores
def rfm_scoring(rfm):
    rfm['R_Score'] = pd.qcut(rfm['Recency'], 4, labels=[4,3,2,1])
    rfm['F_Score'] = pd.qcut(rfm['Frequency'], 4, labels=[1,2,3,4])
    rfm['M_Score'] = pd.qcut(rfm['Monetary'], 4, labels=[1,2,3,4])

    rfm['RFM_Score'] = (
        rfm['R_Score'].astype(int) +
        rfm['F_Score'].astype(int) +
        rfm['M_Score'].astype(int)
    )
    return rfm

# Customer segmentation
def segment_customers(rfm):
    conditions = [
        rfm['RFM_Score'] >= 10,
        rfm['RFM_Score'].between(7, 9),
        rfm['RFM_Score'].between(5, 6),
        rfm['RFM_Score'] < 5
    ]
    labels = ['Platinum', 'Gold', 'Silver', 'Bronze']

    rfm['Segment'] = np.select(conditions, labels)
    return rfm

# Main execution
if __name__ == "__main__":
    df = load_data("data/customer_data.csv")

    rfm = calculate_rfm(
        df,
        customer_id='CustomerID',
        date_col='InvoiceDate',
        amount_col='Amount'
    )

    rfm = rfm_scoring(rfm)
    rfm = segment_customers(rfm)

    print(rfm.head())

    # Visualization
    sns.countplot(x='Segment', data=rfm)
    plt.title("Customer Segmentation Based on RFM")
    plt.show()
