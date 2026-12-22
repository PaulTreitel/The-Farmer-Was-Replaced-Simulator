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
from tests.test_utils import setup_config
from tfwr.sim import *
from tfwr.sim import _farm


def setup_32x32() -> None:
    setup_config(32)


def test_sunflower(benchmark) -> None:
    setup_config(32)
    benchmark.pedantic(sunflower.sunflower_dict, rounds=5, iterations=5)


def test_pumpkin(benchmark) -> None:
    setup_config(32)
    benchmark.pedantic(pumpkin.pumpkin, rounds=5, iterations=5)


def test_cactus(benchmark) -> None:
    setup_config(32)
    benchmark.pedantic(cactus.cactus, rounds=5, iterations=5)


def test_carrot(benchmark) -> None:
    setup_config(32)
    benchmark.pedantic(carrot.carrot, rounds=5, iterations=5)


def test_tree(benchmark) -> None:
    setup_config(32)
    benchmark.pedantic(tree.tree, rounds=5, iterations=5)


def test_maze(benchmark) -> None:
    setup_config(32)
    benchmark.pedantic(maze.maze, rounds=5, iterations=5)


def test_weird_substance(benchmark) -> None:
    setup_config(32)
    benchmark.pedantic(weird_substance.weird_substance_constant, rounds=5, iterations=5)


def test_dinosaur(benchmark) -> None:
    setup_config(32)
    result = benchmark.pedantic(dinosaur_perf, rounds=5, iterations=5)
    assert result == 0, "Dinosaur test failed"


def dinosaur_perf() -> None:
    # This one doesn't really work because it's using my broken dino sample code.
    WORLD_SIZE = get_world_size()
    MIN_COIL_LEN = WORLD_SIZE + (2 * (WORLD_SIZE - 1)) + WORLD_SIZE - 3
    state = dino_advanced.dino_setup()
    while state["tail len"] < 500:
        dino_advanced.dino_goto(state, 0, 31)
        if dino_advanced.get_to_apple_all(state):
            print("Test ended early")
            print(f"my coords: {(get_pos_x(), get_pos_y())}")
            print(f"state is {state}")
            print(f"apple coords: {_farm.data['apple coords']}")
            print_dense_entity_grounds()
            print("Test ended early")
            return -1
        dino_advanced.dino_goto(state, 31, 0)
        if state["tail len"] >= MIN_COIL_LEN:
            dino_advanced.coil(state)
    return 0
