# alberabbas 25280010
from pathlib import Path

from alberabbas_25280010_quality_assess import run_all_assessments
from alberabbas_25280010_clean_transform import run_clean_all
from alberabbas_25280010_explore_viz import run_all_viz

PROCESSED=Path(__file__).resolve().parent/"data"/"processed"
CLEANED = Path(__file__).resolve().parent / "data" / "cleaned"
VIZ_OUT = Path(__file__).resolve().parent / "data" / "visualizations"


def main() -> None:
    # print("DEBUG part2 start")
    print("Part 2: Quality assessment (at least 2 datasets)...")
    run_all_assessments(PROCESSED)
    print("Part 2: Clean and transform, save to data/cleaned/...")
    run_clean_all(processed_dir=PROCESSED, cleaned_dir=CLEANED)
    print("Part 2: Exploratory analysis and visualizations...")
    run_all_viz(cleaned_dir=CLEANED, viz_dir=VIZ_OUT)
    print("Part 2 done. Cleaned:", CLEANED, "| Viz:", VIZ_OUT)


if __name__ == "__main__":
    main()
