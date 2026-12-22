"""Test bush planting and harvesting."""

from tests.test_utils import setup_config
from tfwr.common import East, North
from tfwr.sim import *


def test_bush_farming():
    setup_config(8)

    # Plant bushes on every tile
    for _ in range(get_world_size()):
        for _ in range(get_world_size()):
            plant(Entities.Bush)
            move(East)
        move(North)

    print_entities()
    wood_before = num_items(Items.Wood)
    for _ in range(10):
        do_a_flip()
    print(num_items(Items.Wood))

    # Harvest all bushes
    for _ in range(get_world_size()):
        for _ in range(get_world_size()):
            harvest()
            plant(Entities.Bush)
            move(East)
            print(num_items(Items.Wood))
        move(North)

    wood_after = num_items(Items.Wood)
    assert wood_after == wood_before + 64 * 2 ** (num_unlocked(Unlocks.Trees) - 1)
