"""Layihənin bütün sabitləri: yollar, sütun adları, test parametrləri."""

from pathlib import Path

# config.py -> testing -> src -> layihə qovluğu
PROJECT_ROOT = Path(__file__).resolve().parents[2]

RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
FIGURES_DIR = PROJECT_ROOT / "outputs" / "figures"
REPORTS_DIR = PROJECT_ROOT / "outputs" / "reports"

CONTROL_FILE = RAW_DIR / "control_group.csv"
TEST_FILE = RAW_DIR / "test_group.csv"
PROCESSED_FILE = PROCESSED_DIR / "ab_data_clean.csv"

