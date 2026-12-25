
import os
import boto3
from dotenv import load_dotenv

# Load AWS configuration from .env
load_dotenv()

AWS_REGION = os.getenv("AWS_REGION")
S3_BUCKET = os.getenv("S3_BUCKET")

if not AWS_REGION or not S3_BUCKET:
    raise ValueError("AWS_REGION or S3_BUCKET is missing from .env")

# Create S3 client using AWS CLI credentials
s3 = boto3.client("s3", region_name=AWS_REGION)

# Local folders and their S3 destinations
folders = {
    "data/raw": "ecurated4025/cleaned/raw",
    "data/cleaned": "ecurated4025/cleaned/cleaned",
    "data/curated": "ecurated4025/cleaned/curated"
}

for local_folder, s3_prefix in folders.items():

    if not os.path.isdir(local_folder):
        raise FileNotFoundError(f"Folder not found: {local_folder}")

    for filename in os.listdir(local_folder):

        if filename.lower().endswith(".csv"):

            local_path = os.path.join(local_folder, filename)
            s3_key = f"{s3_prefix}/{filename}"

            s3.upload_file(local_path, S3_BUCKET, s3_key)

            print(f"Uploaded: {local_path} -> s3://{S3_BUCKET}/{s3_key}")

print("\nAll CSV uploads completed successfully!")
