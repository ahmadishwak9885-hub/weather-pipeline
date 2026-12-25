import glob
import os
import sys


def upload_aws(path, name):
    import boto3
    boto3.client("s3").upload_file(path, os.environ["BUCKET"], f"landing/weather/{name}")


def upload_azure(path, name):
    from azure.identity import DefaultAzureCredential
    from azure.storage.filedatalake import DataLakeServiceClient
    url = f"https://{os.environ['STORAGE_ACCOUNT']}.dfs.core.windows.net"
    fs = DataLakeServiceClient(url, credential=DefaultAzureCredential()).get_file_system_client("lake")
    with open(path, "rb") as f:
        fs.get_file_client(f"landing/weather/{name}").upload_data(f, overwrite=True)


upload = upload_aws if sys.argv[1] == "aws" else upload_azure
for p in glob.glob("data/*.parquet"):
    upload(p, os.path.basename(p))
    print("uploaded", p)
