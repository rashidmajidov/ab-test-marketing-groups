import pandas as pd

from testing import config


def clean_columns(df):
    df = df.rename(columns=config.COLUMN_NAMES)
    df["date"] = pd.to_datetime(df["date"], format="%d.%m.%Y")
    return df


def combine_groups(control, test):
    return pd.concat([control, test], ignore_index=True)


def add_metrics(df):
    df = df.copy()
    # Reklam
    df["Frequency"] = df["# of Impressions"] / df["Reach"]
    df["CTR"] = df["# of Website Clicks"] / df["# of Impressions"] * 100
    df["CPC"] = df["Spend [USD]"] / df["# of Website Clicks"]
    df["CPM"] = df["Spend [USD]"] / df["# of Impressions"] * 1000

    # Saytdakı davranış
    df["Search Rate"] = df["# of Searches"] / df["# of Website Clicks"] * 100
    df["View Rate"] = df["# of View Content"] / df["# of Website Clicks"] * 100
    df["Add to Cart Rate"] = df["# of Add to Cart"] / df["# of Website Clicks"] * 100

    # Satış
    df["Cart to Purchase"] = df["# of Purchase"] / df["# of Add to Cart"] * 100
    df["Conversion Rate"] = df["# of Purchase"] / df["# of Website Clicks"] * 100
    df["CPA"] = df["Spend [USD]"] / df["# of Purchase"]

    return df