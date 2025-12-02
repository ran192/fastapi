import pandas as pd
import tkinter as tk
from tkinter import filedialog, messagebox
import os
import pyodbc  # Access 用
import re
from fastapi import UploadFile

def load_data_file():
    """
    GUI 選檔案並讀取數據，支援多種檔案格式。
    返回：DataFrame 或 None
    """
    file_path = filedialog.askopenfilename(
        title="選擇數據檔案",
        filetypes=[
            ("Excel Files", "*.xlsx *.xls"),
            ("CSV Files", "*.csv"),
            ("Access Files", "*.accdb"),
            ("DAV Files", "*.dav"),
            ("All Files", "*.*")
        ]
    )
    if not file_path:
        return None

    try:
        ext = os.path.splitext(file_path)[1].lower()
        if ext in [".xlsx", ".xls"]:
            df = pd.read_excel(file_path)
        elif ext == ".csv":
            df = pd.read_csv(file_path)
        elif ext == ".accdb":
            # 使用 pyodbc 讀取 Access
            conn_str = (
                r'DRIVER={Microsoft Access Driver (*.mdb, *.accdb)};'
                f'DBQ={file_path};'
            )
            conn = pyodbc.connect(conn_str)
            tables = [x.table_name for x in conn.cursor().tables(tableType='TABLE')]
            if not tables:
                messagebox.showerror("錯誤", "Access 檔案中找不到資料表")
                return None
            # 讀取第一個資料表
            df = pd.read_sql(f'SELECT * FROM [{tables[0]}]', conn)
            conn.close()
        elif ext == ".dav":
            # DAV 檔案若為純文字格式，用 CSV 方式讀取
            df = pd.read_csv(file_path)
        else:
            messagebox.showwarning("不支援格式", f"目前不支援此檔案格式: {ext}")
            return None
        return df, file_path
    except Exception as e:
        messagebox.showerror("讀取錯誤", f"無法讀取檔案：{e}")
        return None

def save_upload_file(upload_file: UploadFile, save_dir="uploads") -> str:
    """
    將上傳檔案存到本地，並回傳檔案完整路徑
    :param upload_file: FastAPI 上傳檔案
    :param save_dir: 儲存目錄 (預設 ./uploads)
    :return: 儲存的完整檔案路徑
    """
    os.makedirs(save_dir, exist_ok=True)
    file_path = os.path.join(save_dir, upload_file.filename)

    with open(file_path, "wb") as f:
        f.write(upload_file.file.read())
    return file_path

