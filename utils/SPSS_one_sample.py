from .SPSS_base import SPSSBaseProcess
import pandas as pd
import numpy as np
from scipy import stats
from statsmodels.stats.power import TTestPower
import os

class SPSSOneSample(SPSSBaseProcess):

    def run_process(self, value_cols, popmeans=None):
        if self.df is None:
            raise ValueError("請先上傳檔案")
        df = self.df
        if popmeans is None:
            popmeans = {col: df[col].mean() for col in value_cols}

        results = []
        power_calc = TTestPower()
        for col in value_cols:
            x = df[col].dropna()
            popmean = popmeans.get(col, np.mean(x))
            t_stat, p_val = stats.ttest_1samp(x, popmean)
            mean, sd = np.mean(x), np.std(x, ddof=1)
            se = sd / np.sqrt(len(x))
            dfree = len(x) - 1
            ci = stats.t.interval(0.95, dfree, loc=mean, scale=se)
            d = (mean - popmean) / sd if sd != 0 else 0
            power = power_calc.solve_power(effect_size=abs(d), nobs=len(x), alpha=0.05)
            results.append({
                "Variable": col,
                "Mean": mean,
                "SD": sd,
                "t": t_stat,
                "p": p_val,
                "95%CI_LL": ci[0],
                "95%CI_UL": ci[1],
                "Cohen_d": d,
                "1-β": power,
            })
        df_result = pd.DataFrame(results)
        return self.save_file(df_result, "one_sample")
