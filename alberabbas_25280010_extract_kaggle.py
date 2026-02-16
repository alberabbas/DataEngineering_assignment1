# alberabbas 25280010
import json
from pathlib import Path
from typing import Any

KAGGLE_DATASETS=[
    "patricklford/global-co-emissions",
    "ahmeduzaki/wind-and-solar-energy-production-dataset",
]


def extract_api(output_dir: str|Path|None = None) -> dict[str, Any]:
    try:
        from kaggle.api.kaggle_api_extended import KaggleApi
    except ImportError:
        raise ImportError("Install kaggle: pip install kaggle") from None

    api=KaggleApi()
    api.authenticate()
    # print("DEBUG auth ok")
    parent = Path(__file__).resolve().parent
    base = Path(output_dir) if output_dir else parent/"data"/"raw"/"kaggle"
    base=base.resolve()
    base.mkdir(parents=True,exist_ok=True)

    downloads=[]
    for i,slug in enumerate(KAGGLE_DATASETS,start=1):
        name = slug.split("/")[-1].replace("-", "_") or f"dataset_{i}"
        target_dir = base / "download" / name
        # print("DEBUG downloading", slug)
        target_dir.mkdir(parents=True, exist_ok=True)
        api.dataset_download_files(slug,path=str(target_dir),unzip=True)
        files = list(target_dir.rglob("*")) if target_dir.exists() else []
        file_names=[str(f.relative_to(target_dir)) for f in files if f.is_file()]
        downloads.append({
            "dataset": slug,
            "dataset_path": str(target_dir),
            "files": file_names,
        })
    # print("DEBUG downloads count", len(downloads))
    return {"downloads": downloads}


def load_data(data: dict[str, Any], base_path: str | Path) -> None:
    base_path=Path(base_path)
    base_path.mkdir(parents=True, exist_ok=True)
    manifest = {"downloads": data.get("downloads", [])}
    with open(base_path/"manifest.json", "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    # print("DEBUG manifest written")
