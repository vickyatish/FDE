# Thoughtful Robotics: Package Dispatcher (Python)

This repository contains a simple Python implementation of `sort(width, height, length, mass)` that dispatches packages into `STANDARD`, `SPECIAL`, or `REJECTED` stacks based on volume, dimensions, and mass.

## Rules Recap
- **Bulky** if volume ≥ 1,000,000 cm³ or any dimension ≥ 150 cm.
- **Heavy** if mass ≥ 20 kg.
- **Dispatch**:
  - `REJECTED` if bulky and heavy.
  - `SPECIAL` if bulky or heavy (but not both).
  - `STANDARD` otherwise.

## Project Layout
```
robot_sorter/
  dispatcher.py
  __init__.py

tests/
  test_dispatcher.py

demo.py
README.md
```

## Quick Start

### 1) Create a virtual environment (optional but recommended)
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2) Install test dependencies
```bash
python -m pip install --upgrade pip
pip install -U pytest
```

### 3) Run tests
```bash
PYTHONPATH=. pytest -q
```

### 4) Run the demo
```bash
python3 demo.py
```

### 5) Use the function directly
```python
from robot_sorter.dispatcher import sort

print(sort(100, 100, 100, 19.9))  # SPECIAL (bulky by volume)
print(sort(10, 10, 10, 1))        # STANDARD
print(sort(150, 1, 1, 25))        # REJECTED
```

## Notes
- The implementation validates that inputs are non-negative numbers and raises `TypeError`/`ValueError` otherwise.
- The function intentionally uses a Python conditional expression (ternary) to align with the challenge requirements.
