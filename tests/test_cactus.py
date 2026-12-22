"""Test cactus sorting and harvesting with parametrized layouts."""

import pytest

import tfwr.sim
from tests.test_utils import setup_config
from tfwr.common import East, North
from tfwr.sim import *

VALUES = [
    [[3, 6, 6, 4], [6, 7, 8, 5], [9, 9, 2, 2], [2, 9, 6, 0]],
    [[5, 1, 4, 3], [3, 5, 9, 9], [1, 5, 9, 1], [9, 5, 7, 4]],
    [[8, 3, 1, 9], [2, 1, 4, 4], [6, 1, 1, 2], [7, 1, 3, 7]],
    [[7, 6, 8, 0], [8, 7, 2, 3], [5, 4, 5, 2], [9, 8, 9, 1]],
]

EXPECTS = [
    [[512, 512, 0, 0], [512, 512, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
    [[0, 0, 0, 0], [0, 288, 288, 0], [0, 288, 0, 0], [0, 0, 0, 0]],
    [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 128, 128]],
    [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]],
]


@pytest.mark.parametrize("iter", range(len(VALUES)))
def test_cactus_harvest(iter):
    setup_config(4)

    # Set cactus sizes on each tile
    for y in range(get_world_size()):
        for x in range(get_world_size()):
            till()
            plant(Entities.Cactus)
            tile = tfwr.sim._farm.current_tile
            tile.data["cactus size"] = VALUES[iter][y][x]
            move(East)
        move(North)

    for _ in range(5):
        do_a_flip()

    # Verify harvest amounts match expected values
    for y in range(get_world_size()):
        for x in range(get_world_size()):
            valid, _ = tfwr.sim._farm.harvester._get_valid_cacti()
            mult = tfwr.sim._farm.harvester._get_harvest_mult(Entities.Cactus)
            num_cacti_earned = len(valid) ** 2 * mult
            if len(valid) == 0:
                num_cacti_earned = 0
            assert num_cacti_earned == EXPECTS[iter][y][x]
            move(East)
        move(North)
