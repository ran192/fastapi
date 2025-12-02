from .SPSS_base import SPSSBaseProcess
import pandas as pd
import numpy as np
from scipy import stats
from statsmodels.stats.power import TTestPower
import math

class SPSSPaired(SPSSBaseProcess):

    def run_process(self, target_cols, group_col=None):
        if self.df is None:
            raise ValueError("請先上傳檔案")
        df = self.df
        results = []
        power_calc = TTestPower()

        if group_col and group_col in df.columns:
            groups = sorted(df[group_col].dropna().unique())
            if len(groups) != 2:
                raise ValueError("分組欄位必須恰好兩組")
            g1, g2 = groups
            df1 = df[df[group_col] == g1]
            df2 = df[df[group_col] == g2]
        else:
            df1 = df2 = df

        for col in target_cols:
            x1 = df1[col].fillna(0).to_numpy()
            x2 = df2[col].fillna(0).to_numpy()
            max_len = max(len(x1), len(x2))
            if len(x1) < max_len:
                x1 = np.append(x1, [0]*(max_len - len(x1)))
            if len(x2) < max_len:
                x2 = np.append(x2, [0]*(max_len - len(x2)))
            t_stat, p_val = stats.ttest_rel(x1, x2)
            m1, m2 = np.mean(x1), np.mean(x2)
            sd1, sd2 = np.std(x1, ddof=1), np.std(x2, ddof=1)
            diff = m1 - m2
            se = np.sqrt(sd1**2/len(x1) + sd2**2/len(x2))
            dfree = len(x1) - 1
            ci = stats.t.interval(0.95, dfree, loc=diff, scale=se)
            pooled_sd = np.sqrt((sd1**2 + sd2**2)/2) if (sd1>0 or sd2>0) else 0
            d = diff / pooled_sd if pooled_sd != 0 else 0
            power = power_calc.solve_power(effect_size=abs(d), nobs=len(x1), alpha=0.05)
            results.append({
                "Variable": col,
                "M1": m1,
                "SD1": sd1,
                "M2": m2,
                "SD2": sd2,
                "t": t_stat,
                "p": p_val,
                "95%CI_LL": ci[0],
                "95%CI_UL": ci[1],
                "Cohen_d": d,
                "1-β": power
            })
        df_result = pd.DataFrame(results)
        return self.save_file(df_result, "paired")
