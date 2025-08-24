import os
import time
import zipfile
import subprocess
import requests

from config import settings


def main():
    _output_dir = "output"
    skip_files = settings.IGNORE_IF_EXISTS.split(",")
    response = requests.get(settings.UPDATE_DOWNLOAD_URL, stream=True)
    _extract_dir = os.path.join(os.getcwd(), _output_dir)
    os.makedirs(_extract_dir, exist_ok=True)

    if response.status_code == 200:
        file_zip_name = "update.zip"
        content_disposition = response.headers.get("content-disposition")
        if content_disposition and "filename=" in content_disposition:
            file_zip_name = content_disposition.split("filename=")[-1].strip('"')

        with open(file_zip_name, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    f.write(chunk)

        print(f"Đã lưu file: {file_zip_name}")
        if file_zip_name.lower().endswith(".zip"):
            with zipfile.ZipFile(file_zip_name, "r") as zip_ref:
                for member in zip_ref.infolist():
                    _children_file_name = os.path.basename(member.filename)
                    
                    if _children_file_name in skip_files:
                        _children_file_path = os.path.join(_extract_dir, _children_file_name)
                        if os.path.exists(_children_file_path):
                            print(f"Bỏ qua: {_children_file_name}")
                            continue
                    zip_ref.extract(member, _extract_dir)
                    print(f"Đã giải nén: {_children_file_name}")
    else:
        print("Tải file thất bại:", response.status_code)
    
    _executable_path = os.path.join(_extract_dir, settings.PARENT_APP_EXECUTABLE)
    
    if not os.path.exists(_executable_path):
        print(f"Không tìm thấy file thực thi: {_executable_path}")
    else:
        subprocess.Popen(
            [_executable_path],
            shell=False,
            creationflags=subprocess.CREATE_NEW_CONSOLE,
            cwd=_extract_dir
        )
  

if __name__ == "__main__":
    main()
