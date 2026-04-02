import streamlit as st
import numpy as np
import pandas as pd
import joblib

kmeans=joblib.load('models/kmeans_model.pkl')
scaler=joblib.load('models/scaler.pkl')



st.title('Customer Segmentation')
st.write("Enter customer details to predict the segment.")

age=st.number_input("Age",min_value=18,max_value=100,value=35)
income=st.number_input("Income",min_value=0,max_value=200000,value=15000)
total_spending=st.number_input("Total Spending(Sum Purchase)",min_value=0,max_value=5000,value=1000)
num_web_purchases=st.number_input("Number of Web Purchases",min_value=0,max_value=100,value=10)
num_store_purchases=st.number_input("Number of Store Purchases",min_value=0,max_value=100,value=10)
num_web_visits=st.number_input("Number of Web Visits",min_value=0,max_value=50,value=3)
recency=st.number_input("Recency(days since last purchases)",min_value=0,max_value=365,value=13)



input_data=pd.DataFrame({
    "Age":[age],
    "Income":[income],
    "Total_Spending":[total_spending],
    "NumWebPurchases":[num_web_purchases],
    "NumStorePurchases":[num_store_purchases],
    "NumWebVisitsMonth":[num_web_visits],
    "Recency":[recency]
})


input_scaled=scaler.transform(input_data)


if st.button("Predict Segmentation"):
    cluster=kmeans.predict(input_scaled)[0]
    st.success(f"prediction Segment is:{cluster}")

    st.write("""
        Cluster 0  Premium customer
    
        Cluster 1  Mid Customer
        
        Cluster 2  Digital buyers
        
        Cluster 3  Budget customers
        
        Cluster 4  Target 
        
        Cluster 5  Dormant Customer

    """)