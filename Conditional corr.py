import yfinance as yf
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from collections import defaultdict
tick_list = ['QQQ', 'TLT', 'DBC', 'TIP', 'GLD', 'XLP', 'XLE', 'VNQ', 'XLU', 'XLV']
ASSET_RETURNS = yf.Tickers(tick_list).history(start="2010-02-01", end="2025-02-01", period="1d")["Close"].pct_change().dropna()

def cond_quantile(conditioned_asset, asset_ret, num_quantiles=5):
    ret_copy = asset_ret.copy()
    ret_copy["qbin"] = pd.qcut(x=asset_ret[conditioned_asset], q=num_quantiles, labels=[f"Q{i}" for i in range(1, num_quantiles+1)])

    # Make a dict: quantile -> DataFrame of all rows in that quantile
    return {q: g.drop(columns="qbin") for q, g in ret_copy.groupby("qbin")}

def cond_cov(quantile_dict):
    for quan, rets in quantile_dict.items():
        print(f'{quan}:\n{rets}')
        corr = rets.corr()
        sns.heatmap(corr)
        plt.show()
        

cond_cov(cond_quantile("QQQ", ASSET_RETURNS))
