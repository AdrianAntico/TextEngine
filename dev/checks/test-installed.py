"""Run the TextEngine tests with the interpreter that invoked this script."""
import os
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
raise SystemExit(subprocess.call([sys.executable, "-m", "pytest", str(root / "tests"), "-q"], cwd=root, env=os.environ.copy()))
