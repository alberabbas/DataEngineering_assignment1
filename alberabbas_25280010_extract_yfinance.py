# alberabbas 25280010
from pathlib import Path
from typing import Any

YFINANCE_TICKERS = [
    "NEE",
    "ICLN",
]
YFINANCE_START="2020-01-01"


def extract_api() -> Any:
    import yfinance as yf
    from datetime import datetime

    end=datetime.utcnow().strftime("%Y-%m-%d")
    # print("DEBUG fetch from", YFINANCE_START, "to", end)
    data = yf.download(
        YFINANCE_TICKERS,
        start=YFINANCE_START,
        end=end,
        progress=False,
        group_by="ticker",
        auto_adjust=True,
    )
    # print("DEBUG yfinance shape", data.shape if hasattr(data,"shape") else "?")
    return data


def load_data(data: Any, base_path: str | Path) -> None:
    import pandas as pd

    base_path = Path(base_path)
    base_path.mkdir(parents=True, exist_ok=True)
    out_file = base_path / "prices.csv"
    if isinstance(data, pd.DataFrame):
        data.to_csv(out_file)
    else:
        pd.DataFrame(data).to_csv(out_file)
    # print("DEBUG saved prices.csv")
