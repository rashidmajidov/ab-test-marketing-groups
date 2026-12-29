import pandas as pd

from testing import config


def load_raw():
    control = pd.read_csv(config.CONTROL_FILE, sep=";")
    test = pd.read_csv(config.TEST_FILE, sep=";")
    return control, test


def save_processed(df):
    df.to_csv(config.PROCESSED_DIR / config.PROCESSED_FILE, index=False)


def load_processed():
    return pd.read_csv(config.PROCESSED_DIR / config.PROCESSED_FILE, parse_dates=["Date"])