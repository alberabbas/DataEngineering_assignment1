# alberabbas 25280010
from pathlib import Path
import pandas as pd

PROCESSED_DIR=Path(__file__).resolve().parent/"data"/"processed"


def assess_quality(df: pd.DataFrame, name: str) -> dict:
    missing = df.isnull().sum().sum()
    dupes = df.duplicated().sum()
    # print("DEBUG", name, "missing", missing, "dupes", dupes)
    return {"name": name, "missing": int(missing), "duplicates": int(dupes)}


def run_assess_kaggle(processed_dir: Path | None = None) -> dict:
    processed_dir = processed_dir or PROCESSED_DIR
    path = processed_dir / "kaggle.csv"
    if not path.exists():
        return {"name": "kaggle", "missing": 0, "duplicates": 0}
    df = pd.read_csv(path, nrows=50000)
    return assess_quality(df, "kaggle")


def run_assess_yfinance(processed_dir: Path | None = None) -> dict:
    processed_dir = processed_dir or PROCESSED_DIR
    path = processed_dir / "yfinance.csv"
    if not path.exists():
        return {"name": "yfinance", "missing": 0, "duplicates": 0}
    df = pd.read_csv(path)
    if df.columns.nlevels > 1:
        df.columns = ["_".join(str(c) for c in col).strip("_") for col in df.columns]
    return assess_quality(df, "yfinance")


def run_assess_hn(processed_dir: Path | None = None) -> dict:
    processed_dir = processed_dir or PROCESSED_DIR
    path = processed_dir / "hackernews.csv"
    if not path.exists():
        return {"name": "hackernews", "missing": 0, "duplicates": 0}
    df = pd.read_csv(path)
    return assess_quality(df, "hackernews")


def run_all_assessments(processed_dir: Path | None = None) -> list:
    # print("DEBUG run_all_assessments start")
    out = []
    out.append(run_assess_kaggle(processed_dir))
    out.append(run_assess_yfinance(processed_dir))
    out.append(run_assess_hn(processed_dir))
    for r in out:
        print("Dataset:", r["name"], "| Missing:", r["missing"], "| Duplicates:", r["duplicates"])
    return out
