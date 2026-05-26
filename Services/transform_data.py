import pandas as pd


class transform_data:
    def __init__(self):
        pass

    def summary_metrics(self, df):
        total_sales=df['TotalAmount'].sum()
        avg_sales=df['TotalAmount'].mean() 

        total_quantity=df['Quantity'].sum()

        print("================================")

        print("Total sales: ",total_sales)
        print("Average sales: ",avg_sales)
        print("Total quantity: ",total_quantity)

    def category_sales(self, df):
        category_sales=df.groupby('ProductCategory')['TotalAmount'].sum().reset_index()
        print("================================")
        print("Group-wise aggregations")
        print(category_sales)
        

    def city_sales(self, df):
        city_sales=df.groupby('City')['TotalAmount'].sum().reset_index()
        print("================================")
        print("City-wise sales")
        print(city_sales)

    def data_based_sales(self, df):
        data_based_sales=df.groupby(df['OrderDate'].dt.month)['TotalAmount'].sum().reset_index()
        print("================================")
        print("Date-wise sales")
        print(data_based_sales) 




