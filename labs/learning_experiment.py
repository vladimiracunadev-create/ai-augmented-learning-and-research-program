"""Laboratorio: análisis de datos sintéticos, no investigación sobre personas."""
import sys
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from advanced_learning.cli import report

def main():
    summary = report(ROOT/"datasets/synthetic_learning.csv")
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    print("\nEjercicio: calcula manualmente la brecha de S04 (=95−70), "
          "contrasta con la media de su grupo y explica por qué no indica causalidad.")
if __name__ == "__main__":
    main()
