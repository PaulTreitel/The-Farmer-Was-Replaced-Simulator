import os
import sys

# This is a hack to make sure that the tests can import the main code without having to install it.
# I don't want to convert this to pytest-benchmark because I want the per-subroutine profiling.
_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _root not in sys.path:
    sys.path.insert(0, _root)

import time
from cProfile import Profile
from pstats import SortKey, Stats

from test_utils import setup_config

from samples import (
    cactus,
    carrot,
    dino_advanced,
    maze,
    pumpkin,
    sunflower,
    tree,
    weird_substance,
)
from tfwr.sim import *


def time_limit_test(f, timeout_seconds=5) -> None:
    t0 = time.time()
    execs = 0
    while time.time() - t0 < timeout_seconds:
        f()
        execs += 1
    return execs, time.time() - t0


def test_dinosaur_perf() -> None:
    # This one doesn't really work because it's using my broken dino sample code.
    from tfwr.sim import _farm

    WORLD_SIZE = get_world_size()
    MIN_COIL_LEN = WORLD_SIZE + (2 * (WORLD_SIZE - 1)) + WORLD_SIZE - 3

    state = dino_advanced.dino_setup()
    while state["tail len"] < 850:
        dino_advanced.dino_goto(state, 0, 31)
        if dino_advanced.get_to_apple_all(state):
            print("Test ended early")
            print(f"my coords: {(get_pos_x(), get_pos_y())}")
            print(f"state is {state}")
            print(f"apple coords: {_farm.data['apple coords']}")
            print_dense_entity_grounds()
            print("Test ended early")
            return
        dino_advanced.dino_goto(state, 31, 0)
        if state["tail len"] >= MIN_COIL_LEN:
            dino_advanced.coil(state)
    print_dense_entity_grounds()


ALL_TESTS = [
    ("Sunflower", sunflower.sunflower_dict, Items.Power),
    ("Pumpkin", pumpkin.pumpkin, Items.Pumpkin),
    ("Cactus", cactus.cactus, Items.Cactus),
    ("Carrot", carrot.carrot, Items.Carrot),
    ("Tree", tree.tree, Items.Wood),
    ("Maze", maze.maze, Items.Gold),
    (
        "Weird Substance",
        weird_substance.weird_substance_constant,
        Items.Weird_Substance,
    ),
    ("Dinosaur", test_dinosaur_perf, Items.Bone),
]


def run_test(f, item) -> None:
    setup_config(32)
    with Profile() as profile:
        execs, total_time = time_limit_test(f)
        print(f"Executed {execs} times in {total_time:.2f} seconds")
        print_items()
        print(num_items(item))
        Stats(profile).strip_dirs().sort_stats(SortKey.TIME).print_stats(10)


def run_all_perf_tests() -> None:
    for test_name, test, item in ALL_TESTS:
        print("\n" * 4)
        print(f"STARTING {test_name} PERFORMANCE TEST".upper())
        print()
        run_test(test, item)


run_all_perf_tests()
