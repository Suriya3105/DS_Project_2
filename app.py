import streamlit as st
import pandas as pd
import mysql.connector

import matplotlib.pyplot as plt
import seaborn as sns

from queries import queries



# ---------------------------------
# MYSQL CONNECTION
# ---------------------------------


conn = mysql.connector.connect(

host="localhost",

user="root",

password="1222",

database="food_delivery_analysis",

port="3307"

)



# ---------------------------------
# PAGE CONFIG
# ---------------------------------


st.set_page_config(

page_title="Food Delivery Analytics",

layout="wide"

)



st.title("🍔 Online Food Delivery Analysis Dashboard")



# LOAD DATA


df = pd.read_sql(

"SELECT * FROM food_orders",

conn

)



# ==================================================
# KPI DASHBOARD
# ==================================================


st.sidebar.title("Dashboard Menu")


menu = st.sidebar.radio(

"Select Section",

[

"KPI Dashboard",

"EDA Analysis",

"Feature Engineering",

"SQL Analyst Tasks"

]

)



if menu=="KPI Dashboard":


    col1,col2,col3,col4 = st.columns(4)


    col1.metric(
    "Total Orders",
    len(df)
    )


    col2.metric(
    "Total Revenue",
    f"₹ {df.Final_Amount.sum():,.0f}"
    )


    col3.metric(
    "Average Order Value",
    round(df.Final_Amount.mean(),2)
    )


    col4.metric(
    "Avg Delivery Time",
    round(df.Delivery_Time_Min.mean(),2)
    )



    col5,col6,col7 = st.columns(3)


    col5.metric(

    "Cancellation Rate",

    round(
    (df.Order_Status=="Cancelled").mean()*100,
    2
    )

    )



    col6.metric(

    "Delivery Rating",

    round(df.Delivery_Rating.mean(),2)

    )



    col7.metric(

    "Profit Margin %",

    round(df.Profit_Margin.mean()*100,2)

    )





# ==================================================
# EDA
# ==================================================


elif menu=="EDA Analysis":



    st.header("Exploratory Data Analysis")



    # 1 Distribution


    st.subheader(
    "1. Distribution of Order Values"
    )


    fig,ax=plt.subplots()

    sns.histplot(
    df.Order_Value,
    bins=50,
    kde=True,
    ax=ax
    )

    st.pyplot(fig)




    st.subheader(
    "Delivery Time Distribution"
    )


    fig,ax=plt.subplots()

    sns.histplot(
    df.Delivery_Time_Min,
    bins=50,
    kde=True,
    ax=ax
    )

    st.pyplot(fig)





    # 2 City Cuisine


    st.subheader(
    "2. City Wise Orders"
    )


    city=df.City.value_counts()


    st.bar_chart(city)





    st.subheader(
    "Cuisine Analysis"
    )


    st.bar_chart(
    df.Cuisine_Type.value_counts()
    )





    # 3 Weekend


    st.subheader(
    "3. Weekend vs Weekday Demand"
    )


    st.bar_chart(
    df.Order_Day.value_counts()
    )





    # 4 Distance


    st.subheader(
    "4. Distance vs Delivery Time"
    )


    fig,ax=plt.subplots()


    sns.scatterplot(

    data=df,

    x="Distance_km",

    y="Delivery_Time_Min",

    alpha=.3,

    ax=ax

    )


    st.pyplot(fig)






    # 5 Cancellation


    st.subheader(
    "5. Cancellation Reasons"
    )


    cancel=df[
    df.Order_Status=="Cancelled"
    ].Cancellation_Reason.value_counts()



    st.bar_chart(cancel)







    # 6 Correlation


    st.subheader(
    "6. Correlation Analysis"
    )


    numeric=df.select_dtypes(
    include="number"
    )


    fig,ax=plt.subplots(
    figsize=(10,6)
    )


    sns.heatmap(

    numeric.corr(),

    annot=True,

    cmap="coolwarm",

    ax=ax

    )


    st.pyplot(fig)





# ==================================================
# FEATURE ENGINEERING
# ==================================================


elif menu=="Feature Engineering":



    st.header(
    "Derived Analytical Features"
    )


    features=[


    "Order_Day_Type",

    "Peak_Hour_Flag",

    "Profit_Margin_Percentage",

    "Delivery_Performance",

    "Customer_Age_Group"


    ]



    for f in features:


        st.subheader(f)


        st.write(
        df[f].value_counts()
        )







# ==================================================
# SQL ANALYST TASKS
# ==================================================



else:


    st.header(
    "EDA & Analytics SQL Tasks"
    )


    question=st.sidebar.selectbox(

    "Choose Analysis",

    list(queries.keys())

    )



    result=pd.read_sql(

    queries[question],

    conn

    )


    st.subheader(question)



    st.dataframe(

    result,

    use_container_width=True

    )



    csv=result.to_csv(
    index=False
    )


    st.download_button(

    "Download CSV",

    csv,

    "analysis.csv"

    )