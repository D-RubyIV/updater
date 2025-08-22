import os
import zipfile
import subprocess
import requests

from config import settings


def main():
    response = requests.get(settings.UPDATE_DOWNLOAD_URL, stream=True)

    if response.status_code == 200:
        file_name = "update.zip"
        content_disposition = response.headers.get("content-disposition")
        if content_disposition and "filename=" in content_disposition:
            file_name = content_disposition.split("filename=")[-1].strip('"')

        with open(file_name, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)

        print(f"Đã lưu file: {file_name}")

        if file_name.lower().endswith(".zip"):
            with zipfile.ZipFile(file_name, "r") as zip_ref:
                zip_ref.extractall(os.getcwd())
            print(f"Đã giải nén: {file_name} vào {os.getcwd()}")
    else:
        print("Tải file thất bại:", response.status_code)
    
    subprocess.Popen([settings.PARENT_APP_EXECUTABLE], cwd=os.getcwd())

if __name__ == "__main__":
    main()
