import os
import boto3
from dotenv import load_dotenv

load_dotenv()

s3 = boto3.client('s3')

bucket_name = os.getenv('bucket_name')
s3_key = os.getenv('s3_key')
download_path = os.getenv('download_path')

s3.download_file(bucket_name, s3_key, download_path)

