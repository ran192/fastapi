from .SPSS_base import SPSSBaseProcess
import pandas as pd
import re

class SPSSMergeColumns(SPSSBaseProcess):

    def merge_columns_by_prefix(self, df, new_col_prefix=None):
        pattern = re.compile(r"([a-zA-Z]+)\d+$")
        matched_cols = [col for col in df.columns if pattern.match(col)]
        if not matched_cols:
            raise ValueError("未找到符合格式的欄位 (例: e1, e2)")
        prefixes = {}
        for col in matched_cols:
            prefix = pattern.match(col).group(1)
            prefixes.setdefault(prefix, []).append(col)
        for prefix, cols_to_merge in prefixes.items():
            col_name = new_col_prefix if new_col_prefix else prefix
            if new_col_prefix:
                col_name = f"{new_col_prefix}_{prefix}"
            df[col_name] = df[cols_to_merge].sum(axis=1)
        return df

    def run_process(self, new_col_prefix=None):
        if self.df is None:
            raise ValueError("請先上傳檔案")
        merged_df = self.merge_columns_by_prefix(self.df, new_col_prefix)
        return self.save_file(merged_df, "merge")
