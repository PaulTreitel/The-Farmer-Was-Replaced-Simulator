"""Test maze generation, traversal, and treasure harvesting."""

from tests.test_utils import setup_config
from tfwr.common import East, North, South, West
from tfwr.sim import *


def test_maze():
    setup_config(32)
    plant(Entities.Bush)
    use_item(Items.Weird_Substance, 32 * 9)
    starting = num_items(Items.Gold)

    right = {North: East, East: South, South: West, West: North}
    left = {North: West, West: South, South: East, East: North}
    back = {North: South, South: North, East: West, West: East}
    dir = North
    while get_entity_type() != Entities.Treasure:
        if can_move(right[dir]):
            move(right[dir])
            dir = right[dir]
        elif can_move(dir):
            move(dir)
        elif can_move(left[dir]):
            move(left[dir])
            dir = left[dir]
        else:
            move(back[dir])
            dir = back[dir]
    harvest()
    assert num_items(Items.Gold) == starting + 32 * (9**2)
