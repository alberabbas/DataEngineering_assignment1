# alberabbas 25280010
from pathlib import Path
import pandas as pd

PROCESSED_DIR=Path(__file__).resolve().parent/"data"/"processed"
CLEANED_DIR = Path(__file__).resolve().parent / "data" / "cleaned"


def cleanKaggle(processed_dir: Path, cleaned_dir: Path) -> None:
    path = processed_dir / "kaggle.csv"
    if not path.exists():
        return
    df = pd.read_csv(path, nrows=50000)
    # print("DEBUG cleanKaggle rows before", len(df))
    missing_before = df.isnull().sum().sum()
    df = df.drop_duplicates()
    df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
    df["Emissions"] = pd.to_numeric(df["Emissions"], errors="coerce")
    df["Production"] = pd.to_numeric(df["Production"], errors="coerce")
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.fillna({"Year": 0, "Emissions": 0})
    cleaned_dir.mkdir(parents=True, exist_ok=True)
    num_cols = df.select_dtypes(include=["number"]).columns
    if len(num_cols) > 0:
        summ = df[num_cols].describe()
        summ.to_csv(cleaned_dir / "kaggle_summary_stats.csv")
    df.to_csv(cleaned_dir / "kaggle_cleaned.csv", index=False)
    # print("DEBUG kaggle saved")


def cleanYfinance(processed_dir: Path, cleaned_dir: Path) -> None:
    path = processed_dir / "yfinance.csv"
    if not path.exists():
        return
    try:
        df = pd.read_csv(path, skiprows=[1, 2])
    except Exception:
        df = pd.read_csv(path)
    df = df.dropna(how="all")
    try:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        df = df.dropna(subset=["date"])
    except Exception:
        pass
    df = df.drop_duplicates()
    numeric = df.select_dtypes(include=["number"])
    if not numeric.empty:
        df[numeric.columns] = df[numeric.columns].fillna(numeric.mean())
        summ = df[numeric.columns].describe()
        cleaned_dir.mkdir(parents=True, exist_ok=True)
        summ.to_csv(cleaned_dir / "yfinance_summary_stats.csv")
    cleaned_dir.mkdir(parents=True, exist_ok=True)
    df.to_csv(cleaned_dir / "yfinance_cleaned.csv", index=False)
    # print("DEBUG yfinance saved")


def clean_hn(processed_dir: Path, cleaned_dir: Path) -> None:
    path = processed_dir / "hackernews.csv"
    if not path.exists():
        return
    df = pd.read_csv(path)
    df = df.drop_duplicates()
    df["score"] = pd.to_numeric(df["score"], errors="coerce")
    df["time"] = pd.to_numeric(df["time"], errors="coerce")
    df["score"] = df["score"].fillna(0)
    df["time"] = df["time"].fillna(0)
    cleaned_dir.mkdir(parents=True, exist_ok=True)
    df.to_csv(cleaned_dir / "hackernews_cleaned.csv", index=False)
    # print("DEBUG hn saved")


def run_clean_all(processed_dir: Path | None = None, cleaned_dir: Path | None = None) -> None:
    processed_dir = processed_dir or PROCESSED_DIR
    cleaned_dir = cleaned_dir or CLEANED_DIR
    # print("DEBUG run_clean_all")
    cleanKaggle(processed_dir, cleaned_dir)
    cleanYfinance(processed_dir, cleaned_dir)
    clean_hn(processed_dir, cleaned_dir)
    print("Cleaned data written to:", cleaned_dir)
