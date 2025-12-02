import pandas as pd
import os

class SPSSBaseProcess:
    """Web 版 SPSS 功能基底 class"""
    def __init__(self):
        self.df = None
        self.last_saved_file = None
        self.file_name = None

    def load_file_from_path(self, path):
        self.file_name = os.path.basename(path)
        ext = os.path.splitext(path)[1].lower()
        if ext in [".xls", ".xlsx", ".csv"]:
            self.df = pd.read_excel(path)
        else:
            raise ValueError("不支援檔案格式")
        return self.df

    def save_file(self, df, func_name):
        folder = "outputs"
        os.makedirs(folder, exist_ok=True)
        file_path = os.path.join(folder, f"{func_name}_{self.file_name}")
        df.to_excel(file_path, index=False)
        self.last_saved_file = file_path
        return file_path
