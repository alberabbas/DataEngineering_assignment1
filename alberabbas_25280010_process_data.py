# alberabbas 25280010
import json
from pathlib import Path

import pandas as pd


RAW_DIR = Path(__file__).resolve().parent / "data" / "raw"
PROCESSED_DIR=Path(__file__).resolve().parent/"data"/"processed"


def processKaggle(raw_base: Path, processed_base: Path) -> None:
    manifest_path = raw_base / "kaggle" / "manifest.json"
    if not manifest_path.exists():
        return
    # print("DEBUG processKaggle reading manifest")
    with open(manifest_path, encoding="utf-8") as f:
        manifest = json.load(f)
    downloads = manifest.get("downloads", [])
    all_rows = []
    for d in downloads:
        dataset_path = Path(d["dataset_path"])
        source_label = d.get("dataset", dataset_path.name)
        for fname in d.get("files", []):
            fpath = dataset_path / fname
            if not fpath.suffix.lower() == ".csv":
                continue
            try:
                df = pd.read_csv(fpath, nrows=10000)
                df["_source_dataset"] = source_label
                df["_source_file"] = fname
                all_rows.append(df)
            except Exception:
                continue
    if not all_rows:
        return
    combined = pd.concat(all_rows, ignore_index=True)
    processed_base.mkdir(parents=True, exist_ok=True)
    combined.to_csv(processed_base / "kaggle.csv", index=False)
    with open(processed_base / "kaggle.json", "w", encoding="utf-8") as f:
        json.dump(combined.to_dict(orient="records"), f, indent=2, default=str)
    # print("DEBUG kaggle processed rows", len(combined))


def process_yfinance(raw_base: Path, processed_base: Path) -> None:
    prices_path = raw_base / "yfinance" / "prices.csv"
    if not prices_path.exists():
        return
    df = pd.read_csv(prices_path, index_col=0)
    if df.columns.nlevels > 1:
        df.columns = ["_".join(str(c) for c in col).strip("_") for col in df.columns]
    df.index.name = "date"
    df = df.reset_index()
    processed_base.mkdir(parents=True, exist_ok=True)
    df.to_csv(processed_base / "yfinance.csv", index=False)
    with open(processed_base / "yfinance.json", "w", encoding="utf-8") as f:
        json.dump(df.to_dict(orient="records"), f, indent=2, default=str)
    # print("DEBUG yfinance processed")


def processHn(raw_base: Path, processed_base: Path) -> None:
    combined = []
    for name in ("top_stories", "new_stories"):
        path = raw_base / "hackernews" / f"{name}.json"
        if not path.exists():
            continue
        with open(path, encoding="utf-8") as f:
            stories = json.load(f)
        for s in stories:
            s["_source"] = name
            combined.append(s)
    if not combined:
        return
    df = pd.DataFrame(combined)
    processed_base.mkdir(parents=True, exist_ok=True)
    df.to_csv(processed_base / "hackernews.csv", index=False)
    with open(processed_base / "hackernews.json", "w", encoding="utf-8") as f:
        json.dump(combined, f, indent=2, default=str)
    # print("DEBUG hn processed", len(combined))


def run_process(raw_dir: Path | None = None, processed_dir: Path | None = None) -> None:
    raw_dir = raw_dir or RAW_DIR
    processed_dir = processed_dir or PROCESSED_DIR
    # print("DEBUG run_process raw", raw_dir)
    processKaggle(raw_dir, processed_dir)
    process_yfinance(raw_dir, processed_dir)
    processHn(raw_dir, processed_dir)
    print("Processed data written to:", processed_dir)
