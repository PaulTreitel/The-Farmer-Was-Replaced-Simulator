"""Test pumpkin planting and merging."""

from tests.test_utils import setup_config
from tfwr.common import East, North
from tfwr.sim import *

HARVEST_PER_TILE = 512


def test_pumpkin_plant():
    setup_config(8)

    # Plant pumpkins on every tile using the original spiral pattern
    for _ in range(8):
        for _ in range(8):
            till()
            plant(Entities.Pumpkin)
            move(East)
        move(North)


def test_pumpkin_merge():
    setup_config(32)
    TILE_COUNT = 32 * 32
    before = num_items(Items.Pumpkin)

    # Plant pumpkins over multiple passes to trigger merging
    count = 0
    while count != get_world_size() ** 2:
        count = 0
        for _ in range(get_world_size()):
            for _ in range(get_world_size()):
                if get_ground_type() != Grounds.Soil:
                    till()
                plant(Entities.Pumpkin)
                if can_harvest():
                    count += 1
                move(East)
            move(North)
    harvest()
    assert num_items(Items.Pumpkin) == before + HARVEST_PER_TILE * 6 * TILE_COUNT
