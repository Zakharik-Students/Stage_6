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
    
    format_info = f"""\nValid_dates: {valid_dates}
                    \nNans:\n{nans}
                    \nTicker_date_duplicates: {tick_date_dupls}
                    \nDate_range: {first_date} - {last_date}"""
    return format_info

