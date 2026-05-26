import boto3
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

def read_csv_from_s3():
    s3=boto3.client('s3')

    bucket_name=os.getenv('bucket_name')
    file_key=os.getenv('file_key')

    obj=s3.get_object(Bucket=bucket_name,Key=file_key)

    df=pd.read_csv(obj['Body'])
    return df