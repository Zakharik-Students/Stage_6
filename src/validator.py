import pandas as pd

def validate(data): # -> dict

    try:
        data["date"] = pd.to_datetime(data["date"]).dt.date
        valid_dates = True
    except pd.DateParseError:
        valid_dates = False

    first_date = data["date"].min()
    last_date = data["date"].max()

    nans = data.isna().sum()
    tick_date_dupls = data.duplicated(subset=["ticker", "date"]).sum()
    
    return dict(
            zip(["valid_dates", "nans", "tick_date_dupls", "date range"],
            [valid_dates, nans, tick_date_dupls, f"{first_date} - {last_date}"])
)


