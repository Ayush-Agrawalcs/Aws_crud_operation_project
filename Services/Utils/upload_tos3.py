import boto3
import os
from dotenv import load_dotenv
load_dotenv()



s3=boto3.client('s3')
bucket_name=os.getenv('bucket_name')
file_path=os.getenv('file_path')
s3_key=os.getenv('s3_key')
s3.upload_file(file_path,bucket_name,s3_key)

print("file uploded succefully")
