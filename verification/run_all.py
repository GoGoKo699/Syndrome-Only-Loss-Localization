"""Run all finite checks; invoke from any directory with Python 3.10+."""

from pathlib import Path
import subprocess
import sys

here=Path(__file__).resolve().parent
for name in ('geometry.py','seam_classifier.py','shor_exact.py','isolated_gauge.py','readout_bounds.py'):
    print(f'--- {name} ---',flush=True)
    subprocess.run([sys.executable,str(here/name)],check=True)
print('All finite verification checks passed.')
