"""Exécute les tests existants sans modèle, microphone ni chemin propre au PC."""
from pathlib import Path
import os
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
engine = root / 'moteur'
env = dict(os.environ, HF_HUB_OFFLINE='1', TRANSFORMERS_OFFLINE='1', PYTHONIOENCODING='utf-8')
# NumPy doit être importé avant les sondes d'import simulées des autotests.
worker_test = (
    'import numpy, runpy, sys; '
    'sys.path.insert(0, sys.argv[1]); '
    'sys.argv = [sys.argv[1] + "/echo_worker.py", "--self-test"]; '
    'runpy.run_path(sys.argv[0], run_name="__main__")'
)
commands = [
    [sys.executable, '-B', '-c', worker_test, str(engine)],
    [sys.executable, '-B', '-m', 'unittest', 'discover', '-s', str(engine), '-p', 'test_*.py', '-v'],
]
for command in commands:
    result = subprocess.run(command, cwd=root, env=env)
    if result.returncode:
        raise SystemExit(result.returncode)
