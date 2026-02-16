# alberabbas 25280010
from pathlib import Path
import pandas as pd

CLEANED_DIR=Path(__file__).resolve().parent/"data"/"cleaned"
VIZ_DIR = Path(__file__).resolve().parent / "data" / "visualizations"


def loadCleanedYfinance(cleaned_dir: Path) -> pd.DataFrame | None:
    path = cleaned_dir / "yfinance_cleaned.csv"
    if not path.exists():
        return None
    df = pd.read_csv(path)
    col = [c for c in df.columns if "date" in c.lower()]
    if col:
        df[col[0]] = pd.to_datetime(df[col[0]], errors="coerce")
        df = df.dropna(subset=[col[0]])
    return df


def load_cleaned_kaggle(cleaned_dir: Path) -> pd.DataFrame | None:
    path = cleaned_dir / "kaggle_cleaned.csv"
    if not path.exists():
        return None
    return pd.read_csv(path, nrows=50000)


def loadCleanedHn(cleaned_dir: Path) -> pd.DataFrame | None:
    path = cleaned_dir / "hackernews_cleaned.csv"
    if not path.exists():
        return None
    return pd.read_csv(path)


def viz_temporal(cleaned_dir: Path, viz_dir: Path) -> None:
    df = loadCleanedYfinance(cleaned_dir)
    if df is None or len(df) < 2:
        return
    date_col = [c for c in df.columns if "date" in c.lower()]
    num_cols = [c for c in df.columns if c != date_col[0] and pd.api.types.is_numeric_dtype(df[c])]
    if not date_col or not num_cols:
        return
    x = df[date_col[0]]
    y = df[num_cols[0]]
    import matplotlib.pyplot as plt
    viz_dir.mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(10, 4))
    plt.plot(x, y)
    plt.xlabel("Date")
    plt.ylabel("Close Price")
    plt.title("Stock Close Price Over Time (Climate Tech)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(viz_dir / "temporal_close_price.png")
    plt.close()
    # print("DEBUG saved temporal_close_price.png")


def viz_categorical(cleaned_dir: Path, viz_dir: Path) -> None:
    df = loadCleanedHn(cleaned_dir)
    if df is None or "_source" not in df.columns:
        df = load_cleaned_kaggle(cleaned_dir)
        if df is None or "Source" not in df.columns:
            return
        counts = df["Source"].value_counts()
    else:
        counts = df["_source"].value_counts()
    import matplotlib.pyplot as plt
    viz_dir.mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(8, 4))
    counts.plot(kind="bar")
    plt.xlabel("Category")
    plt.ylabel("Count")
    plt.title("Frequency by Category")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.savefig(viz_dir / "categorical_frequency.png")
    plt.close()
    # print("DEBUG saved categorical_frequency.png")


def viz_correlation(cleaned_dir: Path, viz_dir: Path) -> None:
    df = loadCleanedYfinance(cleaned_dir)
    if df is None:
        return
    num = df.select_dtypes(include=["number"])
    if num.shape[1] < 2:
        return
    num = num.iloc[:, :6]
    import seaborn as sns
    import matplotlib.pyplot as plt
    viz_dir.mkdir(parents=True, exist_ok=True)
    plt.figure(figsize=(8, 6))
    sns.heatmap(num.corr(), annot=True, fmt=".2f", cmap="coolwarm")
    plt.title("Correlation Between Variables (YFinance)")
    plt.tight_layout()
    plt.savefig(viz_dir / "correlation_heatmap.png")
    plt.close()
    # print("DEBUG saved correlation_heatmap.png")


def run_all_viz(cleaned_dir: Path | None = None, viz_dir: Path | None = None) -> None:
    cleaned_dir = cleaned_dir or CLEANED_DIR
    viz_dir = viz_dir or VIZ_DIR
    # print("DEBUG run_all_viz")
    viz_temporal(cleaned_dir, viz_dir)
    viz_categorical(cleaned_dir, viz_dir)
    viz_correlation(cleaned_dir, viz_dir)
    print("Visualizations written to:", viz_dir)
