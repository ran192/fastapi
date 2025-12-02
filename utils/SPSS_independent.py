from .SPSS_base import SPSSBaseProcess
import pandas as pd
import numpy as np
from scipy import stats
from statsmodels.stats.power import TTestIndPower
import math

class SPSSIndependent(SPSSBaseProcess):

    def run_process(self, group_col, value_cols):
        if self.df is None:
            raise ValueError("請先上傳檔案")
        df = self.df
        results = []
        power_calc = TTestIndPower()
        groups = sorted(df[group_col].dropna().unique())
        if len(groups) != 2:
            raise ValueError("分組欄位必須恰好兩組")
        g1, g2 = groups
        x1_data = df[df[group_col] == g1]
        x2_data = df[df[group_col] == g2]

        for col in value_cols:
            x1 = x1_data[col].dropna()
            x2 = x2_data[col].dropna()
            t_stat, p_val = stats.ttest_ind(x1, x2, equal_var=False)
            mean1, mean2 = np.mean(x1), np.mean(x2)
            sd1, sd2 = np.std(x1, ddof=1), np.std(x2, ddof=1)
            diff = mean1 - mean2
            se = math.sqrt(sd1**2/len(x1) + sd2**2/len(x2))
            dfree = len(x1) + len(x2) - 2
            ci = stats.t.interval(0.95, dfree, loc=diff, scale=se)
            pooled_sd = math.sqrt(((len(x1)-1)*sd1**2 + (len(x2)-1)*sd2**2) / dfree)
            d = diff / pooled_sd if pooled_sd != 0 else 0
            power = power_calc.solve_power(effect_size=abs(d), nobs1=len(x1), alpha=0.05)
            results.append({
                "Variable": col,
                "M1": mean1,
                "SD1": sd1,
                "M2": mean2,
                "SD2": sd2,
                "t": t_stat,
                "p": p_val,
                "95%CI_LL": ci[0],
                "95%CI_UL": ci[1],
                "Cohen_d": d,
                "1-β": power
            })
        df_result = pd.DataFrame(results)
        return self.save_file(df_result, "independent")
