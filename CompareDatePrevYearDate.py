"""Match the nth weekday in the same month one year earlier."""
from datetime import timedelta

import pandas as pd


def get_comparable_date(day):
    if pd.isna(day):
        return pd.NaT
    first = day.replace(year=day.year - 1, month=day.month, day=1)
    offset = (day.weekday() - first.weekday()) % 7
    match = first + timedelta(days=offset + 7 * ((day.day - 1) // 7))
    return match if match.month == day.month else pd.NaT


if __name__ == "__main__":
    yesterday = pd.Timestamp.today().normalize() - timedelta(days=1)
    df = pd.DataFrame({"date": pd.date_range("2022-01-01", yesterday)[::-1]})
    df["comparable_date"] = df["date"].map(get_comparable_date)
    print(df.head(10))
