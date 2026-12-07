#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")"

if [[ -n "${LCS_ED_PYTHON:-}" ]]; then
    python_bin="$LCS_ED_PYTHON"
elif [[ -n "${VIRTUAL_ENV:-}" ]]; then
    python_bin=python
else
    if [[ ! -f .venv/pyvenv.cfg ]]; then
        if command -v python >/dev/null; then
            python -m venv .venv
        else
            python3 -m venv .venv
        fi
    fi
    if [[ -x .venv/Scripts/python.exe ]]; then
        python_bin=.venv/Scripts/python.exe
    else
        python_bin=.venv/bin/python
    fi
fi

if ! "$python_bin" - <<'PY'
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

for line in Path("requirements.txt").read_text(encoding="utf-8").splitlines():
    requirement = line.split("#", 1)[0].strip()
    if not requirement:
        continue
    name, pin, expected = requirement.partition("==")
    if not pin:
        raise SystemExit(1)
    try:
        if version(name.strip()) != expected.strip():
            raise SystemExit(1)
    except PackageNotFoundError:
        raise SystemExit(1)
PY
then
    "$python_bin" -m pip install -r requirements.txt
else
    printf '%s\n' 'Requirements already installed.'
fi

"$python_bin" -m algorithms.main
"$python_bin" -m scripts.gen_data
"$python_bin" -m scripts.run_tests
"$python_bin" -m scripts.benchmark
"$python_bin" -m scripts.plot_figures
"$python_bin" -m apps.diff tests/diff_before.txt tests/diff_after.txt
