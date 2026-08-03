from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
CARDS_DIR = BASE_DIR / "cards"
HEROES_DIR = BASE_DIR / "heroes"
REPORTS_DIR = BASE_DIR / "reports"
EXPORTS_DIR = BASE_DIR / "exports"

HEROES_FILE = DATA_DIR / "heroes.json"
CARDS_FILE = DATA_DIR / "cards.json"
REPORT_FILE = REPORTS_DIR / "reports.json"
