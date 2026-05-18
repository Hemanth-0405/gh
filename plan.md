# Plan

1. `storage.py`: JSON read/write helpers with corruption detection and atomic save.
2. `logic.py`: add/list/summary functions operating on in-memory list of dicts.
3. `main.py`: `argparse` CLI validating inputs and wiring storage+logic.
4. Tests: manual checkpoints in README.
