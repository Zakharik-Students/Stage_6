import pandas as pd

def rm_nan_tickers(data):
    data = data.loc[~data["ticker"].isna()]
    return data

def fill_open(data):
    data["open"] = data["open"].fillna(data.groupby("ticker")["close"].shift(1))
    return data

def fill_close(data):
    data["close"] = data["close"].fillna(data.groupby("ticker")["open"].shift(-1))
    return data

def fill_volume(data):
    data["volume"] = data["volume"].interpolate()
    return data


def clear_data(data):  # -> DataFrame
    data_cp = data.copy()
    data_cp = data_cp.sort_values(["ticker", "date"]).reset_index(drop=True)

    data_cp = rm_nan_tickers(data_cp)
    data_cp = fill_open(data_cp)
    data_cp = fill_close(data_cp)
    data_cp = fill_volume(data_cp)

    return data_cp


