from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = [
    "validate_corpus.py",
    "publication_profile.py",
    "source_analysis.py",
    "author_analysis.py",
    "keyword_profile.py",
    "keyword_network.py",
    "country_affiliation_review.py",
]

for script in SCRIPTS:
    print(f"\n=== Running {script} ===")
    subprocess.run([sys.executable, str(ROOT / "scripts" / script)], check=True)

print("\nConfigured workflows completed. Review source-title variants and affiliation strings before definitive rankings.")
