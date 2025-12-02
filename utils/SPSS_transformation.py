from .SPSS_base import SPSSBaseProcess
import pandas as pd

class SPSSTransformation(SPSSBaseProcess):

    def transform_columns(self, df, columns, mapping):
        df_copy = df.copy()
        for col in columns:
            if col in df_copy.columns:
                df_copy[col] = df_copy[col].map(lambda x: mapping.get(x, x))
        return df_copy

    def run_process(self, columns, mapping):
        if self.df is None:
            raise ValueError("請先上傳檔案")
        transformed_df = self.transform_columns(self.df, columns, mapping)
        return self.save_file(transformed_df, "transformation")
