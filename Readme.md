# Customer Segmentation Using RFM Analysis

## Project Overview
This project focuses on Customer Segmentation using the RFM (Recency, Frequency, Monetary) analysis technique.  
RFM is a proven marketing analytics method used to identify high-value customers and group customers based on purchasing behavior.

The project analyzes transactional data to:
- Measure how recently a customer purchased (Recency)
- How often they purchase (Frequency)
- How much they spend (Monetary)

Customers are then segmented into loyalty groups such as **Platinum, Gold, Silver, and Bronze**.


## Objectives
- Perform data cleaning and preprocessing on customer transaction data
- Calculate RFM metrics for each customer
- Assign RFM scores using quantiles
- Segment customers based on overall RFM score
- Provide actionable insights for marketing and retention strategies


## Methodology
1. Load and explore transaction data
2. Compute RFM metrics
3. Normalize and score RFM values
4. Create customer segments based on RFM score
5. Visualize customer distribution and insights


## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Jupyter Notebook

## Customer Segments
| Segment   | Description |
|----------|-------------|
| Platinum | Highly loyal, high-value customers |
| Gold     | Frequent and valuable customers |
| Silver   | Moderate engagement customers |
| Bronze   | Low-value or at-risk customers |

## How to Run the Project
pip install -r requirements.txt
python src.py
