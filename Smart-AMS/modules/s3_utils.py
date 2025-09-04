# s3_utils.py



import boto3
import os

BUCKET_NAME = "smartagrisys"
s3 = boto3.client("s3")

def upload_file_to_s3(filepath):
    key = os.path.basename(filepath)
    s3.upload_file(filepath, BUCKET_NAME, key)
    return f"https://{BUCKET_NAME}.s3.amazonaws.com/{key}"
