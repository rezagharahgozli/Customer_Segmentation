# Customer Segmentation

This project is a simple machine learning web application built with Streamlit for customer segmentation.  
The app takes customer information as input, scales the data using a saved scaler, and predicts the customer segment using a trained KMeans clustering model.

## Project Overview

The goal of this project is to classify customers into different segments based on their demographic and purchasing behavior.  
This kind of segmentation can help businesses better understand their customers and improve marketing strategies.

## Features

- User-friendly Streamlit interface
- Accepts customer information as input
- Loads a trained KMeans model
- Loads a saved scaler for preprocessing
- Predicts customer segment instantly
- Displays the meaning of each customer cluster

## Input Features

The application uses the following customer features:

- Age
- Income
- Total Spending
- Number of Web Purchases
- Number of Store Purchases
- Number of Web Visits per Month
- Recency

## Customer Segments

The model predicts one of the following customer groups:

- Cluster 0: Premium Customer
- Cluster 1: Mid Customer
- Cluster 2: Digital Buyers
- Cluster 3: Budget Customers
- Cluster 4: Target Customer
- Cluster 5: Dormant Customer

## Technologies Used

- Python
- Streamlit
- NumPy
- Pandas
- Joblib
- Scikit-learn

## Libraries

```python

[//]: # (import streamlit as st)

[//]: # (import numpy as np)

[//]: # (import pandas as pd)

[//]: # (import joblib)
```


## How to Run
Clone the repository:
git clone https://github.com/your-username/your-repository-name.git
cd your-repository-name
Install the required libraries:
pip install streamlit numpy pandas joblib scikit-learn
Run the application:
streamlit run app.py
How It Works

First, the user enters customer information in the app interface.
Then the input data is converted into a pandas DataFrame.
After that, the saved scaler transforms the data.
Finally, the trained KMeans model predicts the customer segment.

## Use Case

This project can be useful for:

Customer behavior analysis
Marketing strategy improvement
Business intelligence
Identifying valuable customer groups
Future Improvements
Add visualizations for customer clusters
Show segment descriptions more clearly
Deploy the application online
Add model evaluation and clustering analysis
Improve UI design

## Author:

Mohammadreza Gharahgozlee

Github= https://github.com/rezagharahgozli