"""Exécute la chaîne 01 -> 05b de bout en bout (Restart & Run All) et réécrit data/processed/.

    python run_pipeline.py            # tout
    python run_pipeline.py 03 04      # seulement certains notebooks (préfixe du nom)

Les notebooks sont exécutés sur une copie : les fichiers du dépôt restent sans sorties
(les notebooks se fusionnent mal dans Git). Pour garder les sorties : --keep-outputs.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ORDRE = ["01_cleaning", "02_EDA", "03_ACP", "04_clusters", "05_prediction", "05b_prescription"]


def main(args):
    garder = "--keep-outputs" in args
    prefixes = [a for a in args if not a.startswith("--")]
    cibles = [n for n in ORDRE if not prefixes or any(n.startswith(p) for p in prefixes)]
    with tempfile.TemporaryDirectory() as tmp:
        for nom in cibles:
            print(f"==> {nom}", flush=True)
            sortie = ROOT / "notebooks" if garder else Path(tmp)
            subprocess.run(
                [sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute",
                 "--ExecutePreprocessor.timeout=900", "--output-dir", str(sortie), "--output", f"{nom}.ipynb",
                 str(ROOT / "notebooks" / f"{nom}.ipynb")],
                cwd=ROOT / "notebooks", check=True)
    print("Terminé. Fichiers d'échange dans data/processed/")


if __name__ == "__main__":
    main(sys.argv[1:])
