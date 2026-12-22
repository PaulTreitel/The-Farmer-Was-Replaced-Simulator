# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

The Farmer Was Replaced() Simulator is a Python simulator for the Roblox game "The Farmer Was Replaced()". It lets you write farm-automation code using the game's function set, run it outside the game (without the game's code-execution slowdown), and iterate on strategies before using them in-game. See README.md for the feature list, the features not implemented (Megafarm, Simulate, Leaderboard, most hat unlocks, the ? Upgrade), and the provided config/print functions.

## Dependencies and setup

- Dependencies: `typing-extensions` (runtime), `pytest` and `pytest-benchmark` (tests). Install with `pip install -r requirements.txt` inside a virtualenv.
- Python 3.10+ (the code uses `match` statements throughout).
- The simulator no longer depends on the current working directory: `tfwr/common.py` locates `unlock_costs.json` relative to its own file, so you can run `python3 /path/to/repo/main.py` from anywhere. When running a script by path, Python puts that script's directory on `sys.path`, so `import tfwr` resolves correctly.
- Entry point: `main.py` contains `from tfwr.sim import *` followed by `# YOUR CODE HERE` — write farm-automation code there and run `python3 main.py`.
- The package is installed in editable mode: `pip install -e .` (from the repo root).

## Virtualenv setup (recommended)

```
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/pip install -e .
```

## Common commands

Run the simulator:

```
python3 main.py
```

Run all tests (pytest):

```
.venv/bin/python -m pytest tests/
```

Run a single test file:

```
.venv/bin/python -m pytest tests/test_<name>.py   # e.g. tests/test_bush.py, tests/test_dino.py
```

Run the performance tests:

```
.venv/bin/python -m pytest tests/perf_test.py
```

Tests are written with pytest and live under `tests/`. `tests/conftest.py` provides an autouse `reset_farm` fixture that resets the `tfwr.sim._farm` singleton before every test, so tests are isolated regardless of execution order. Shared helpers live in `tests/test_utils.py` (`setup_config(size)` unlocks everything, gives 1e9 of each item, sets the world size; `goto(x, y)` moves the drone to a coordinate). The old standalone-script/cProfile approach is retired — do not add new top-level `assert` scripts; write pytest test functions instead.

## Architecture

The simulation is the `tfwr/` package, driven by a module-level singleton:

- `tfwr/sim.py` — the public game interface imported by user code (`from tfwr.sim import *`). Holds the module-level `_farm = Farm()` singleton and exposes every in-game function (`move`, `plant`, `harvest`, `can_harvest`, `get_tick_count`, `get_time`, `use_item`, `unlock`, `change_hat`, `measure`, ...), config functions (`config_unlock_all`, `config_set_items`, `config_give_items`, `wait_real_seconds`), and print functions (`print_entities`, `print_full`, `print_tile`, `print_items`, `print_unlocks`, ...). Most functions delegate straight to `_farm`.
- `tfwr/farm.py` — `Farm` class: the source of truth for farm state (items, unlocks, tile grid, drone position/hat, timer, harvester, persistent `data`). Implements the game-interface methods, unlock prerequisites (`UNLOCK_PREREQS`), cost spending, and the warning-throttling logic.
- `tfwr/farm_tile.py` — `FarmTile`: per-tile state (entity, grounds, water level, growth left, infection, companion, data).
- `tfwr/common.py` — enums (`Direction`, `Grounds`, `Entities`, `Items`, `Unlocks`, `Hats`) and all constant data: `UNLOCK_COSTS` (loaded at import from `tfwr/unlock_costs.json`), `UNLOCK_PREREQS`, `BASE_PLANT_COSTS`, `PLANT_GROWTH_TIME_SECS`, `FUNC_PREREQS` (maps each sim function to its unlock requirements), `PLANTABLE`, `REQUIRES_SOIL`, `TICKS_PER_SECOND = 400`.
- `tfwr/harvester.py` — `Harvester`: entity-specific harvest logic (basic crops, pumpkin merging, sunflower power tiers, cactus adjacency validation, maze treasure, dinosaur bone scoring).
- `tfwr/timer.py` — `Timer`: tick counting, execution-speed upgrades, power-based speedup, the plant growth queue, automatic water/fertilizer generation, and pumpkin square-merge detection (Fenwick tree + disjoint set).
- `tfwr/persist.py` — `save_game(filepath)` / `load_game(filepath)` to JSON (tiles, items, unlocks, drone position, hat, farm data; undersized farms reset on save unless `allow_small_farm=True`).
- `tfwr/maze.py` — maze generation and reuse.
- `tfwr/disjoint_set.py`, `tfwr/fenwick_tree.py` — data structures used by pumpkin merging.
- `tfwr/farm_print.py` — all terminal print formatting.

Key behaviors to keep in mind:

- The simulator only counts ticks for calls to the provided sim functions, not for ordinary Python operations, so `get_tick_count()` is a substantial undercount vs the real game.
- Spin loops like `while not can_harvest(): pass` will not let plants grow — use `do_a_flip()` or `pet_the_piggy()` (each advances 1 second / 400 ticks) instead. See the README's ⚠️ warning about spin code.
- World size is gated by the Expand unlock; valid sizes come from `EXPAND_SIZES` in `common.py`.
- `set_world_size()` clears and resets the farm.

## Conventions

- User automation code goes in `main.py`; example automations live in `samples/` (carrot, bush, tree, sunflower, pumpkin, cactus, dino_simple, dino_advanced, maze, weird_substance, grass, utility).
- Prefer `from tfwr.sim import *` for sim functions; enums/constants come from `tfwr.common` (e.g. `Entities.Carrot`, `Items.Wood`, `Unlocks.Speed`, `Direction.North`).
- Tests are pytest functions under `tests/` using helpers from `tests/test_utils.py`. To add a test, create `tests/test_<name>.py` with `test_*` functions and run via `.venv/bin/python -m pytest tests/test_<name>.py`.
- If you change unlock data or costs, check `tfwr/unlock_costs.json` (loaded at import time by `common.py`) and any tests that rely on specific costs or yields.
