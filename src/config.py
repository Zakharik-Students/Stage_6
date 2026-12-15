from pathlib import Path

# Paths
PROJECT_ROOT: Path = Path(__file__).resolve().parent.parent    # Stage_6/

DATA_DIR: Path = PROJECT_ROOT / "data"                    # Stage_6/data/
SAMPLE_CSV: Path = DATA_DIR / "sample.csv"                # Stage_6/data/sample.csv

OUTPUTS_DIR: Path = PROJECT_ROOT / "output" / "charts"    # Stage_6/output/ 

# Consts
EXPECTED_COLUMNS: tuple[str, ...] = (
    "ticker",
    "date",
    "open",
    "high",
    "low",
    "close",
    "volume",
)

