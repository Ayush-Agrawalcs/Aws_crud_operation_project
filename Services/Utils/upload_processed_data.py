from s3_utils import  read_csv_from_s3
import pandas as pd
import boto3
from io import StringIO
import os 
from dotenv import load_dotenv


df=read_csv_from_s3()


df['OrderDate']=pd.to_datetime(df['OrderDate'])


category_sales=df.groupby('ProductCategory')['TotalAmount'].sum().reset_index()
data_based_sales=df.groupby(df['OrderDate'].dt.month)['TotalAmount'].sum().reset_index()


s3=boto3.client('s3')

bucket_name=os.getenv('bucket_name')

category_buffer=StringIO()

category_sales.to_csv(
    category_buffer,
    index=False
)

s3.put_object(Bucket=bucket_name,Key='processed/category_sales.csv',Body=category_buffer.getvalue())


monthly_buffer=StringIO()

data_based_sales.to_csv(
    monthly_buffer,
    index=False
)

s3.put_object(Bucket=bucket_name,Key='processed/data_based_sales.csv',Body=monthly_buffer.getvalue())