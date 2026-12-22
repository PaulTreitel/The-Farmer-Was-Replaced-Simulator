"""Test polyculture companion planting with trees."""

from tests.test_utils import setup_config
from tfwr.common import East, North
from tfwr.sim import *

MIN_HARVEST_SIZE = 5 * 2 ** (num_unlocked(Unlocks.Trees) - 1)


def test_polyculture():
    setup_config(16)
    config_unlock_all()
    companions = {}
    farm_tiles = get_world_size() ** 2

    # Plant trees on alternating tiles, record companions
    for i in range(get_world_size()):
        for j in range(get_world_size()):
            till()
            if (i + j) % 2 == 0:
                plant(Entities.Tree)
                e, (x, y) = get_companion()
                companions[(x, y)] = e
            move(East)
        move(North)

    wood_before = num_items(Items.Wood)

    # Plant companions on the remaining tiles
    for y in range(get_world_size()):
        for x in range(get_world_size()):
            if (x, y) in companions and (x + y) % 2 != 0:
                plant(companions[(x, y)])
            move(East)
        move(North)

    # Harvest all trees and verify wood production
    companions_harvested = 0
    for i in range(get_world_size()):
        for j in range(get_world_size()):
            if get_entity_type() == Entities.Tree:
                old = num_items(Items.Wood)
                harvest()
                harvest_size = num_items(Items.Wood) - old
                if harvest_size > 10_000:
                    companions_harvested += 1
                assert harvest_size >= MIN_HARVEST_SIZE
            move(East)
        move(North)

    assert num_items(Items.Wood) > wood_before + farm_tiles * MIN_HARVEST_SIZE
    assert companions_harvested > 0
