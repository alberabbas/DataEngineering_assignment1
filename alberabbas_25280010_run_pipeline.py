# alberabbas 25280010
from pathlib import Path

from alberabbas_25280010_extract_kaggle import extract_api as extract_kaggle_api,load_data as load_kaggle_data
from alberabbas_25280010_extract_yfinance import extract_api as extract_yfinance_api, load_data as load_yfinance_data
from alberabbas_25280010_extract_hn import extract_api as extract_hn_api,load_data as load_hn_data
from alberabbas_25280010_process_data import run_process


RAW_DATA_DIR=Path(__file__).resolve().parent/"data"/"raw"
PROCESSED_DATA_DIR = Path(__file__).resolve().parent / "data" / "processed"


def run_extract_and_load() -> None:
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
    # print("DEBUG: starting kaggle")
    print("Extracting from Kaggle (2 datasets)...")
    kaggle_data=extract_kaggle_api(output_dir=RAW_DATA_DIR/"kaggle")
    # print("DEBUG kaggle_data keys", kaggle_data.keys())
    load_kaggle_data(kaggle_data,RAW_DATA_DIR/"kaggle")
    print("Kaggle done.")
    # print("DEBUG: now yfinance")
    print("Extracting from Yahoo Finance (2 stocks)...")
    yfinance_data = extract_yfinance_api()
    load_yfinance_data(yfinance_data, RAW_DATA_DIR / "yfinance")
    print("Yahoo Finance done.")
    print("Extracting from Hacker News (top + new stories)...")
    hn_data=extract_hn_api()
    # print("DEBUG hn top count", len(hn_data.get("top_stories",[])))
    load_hn_data(hn_data, RAW_DATA_DIR / "hackernews")
    print("Hacker News done.")
    print("Raw data stored in:", RAW_DATA_DIR)


def run_full_pipeline() -> None:
    # print("DEBUG run_full_pipeline start")
    run_extract_and_load()
    print("Processing raw data...")
    run_process(raw_dir=RAW_DATA_DIR,processed_dir=PROCESSED_DATA_DIR)
    print("Pipeline finished.")
    print("  Raw:      ", RAW_DATA_DIR)
    print("  Processed:", PROCESSED_DATA_DIR)


if __name__ == "__main__":
    run_full_pipeline()
