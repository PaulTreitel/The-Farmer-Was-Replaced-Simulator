"""Shared helpers for The Farmer Was Replaced() Simulator tests."""

from tfwr.sim import *


def goto(x, y=None) -> None:
    if y is None:
        x, y = x
    while get_pos_x() < x:
        move(East)
    while get_pos_x() > x:
        move(West)
    while get_pos_y() < y:
        move(North)
    while get_pos_y() > y:
        move(South)


def setup_config(size) -> None:
    all_unlocks = {k: UNLOCK_COUNTS[k] for k in UNLOCK_COUNTS}
    all_unlocks[Unlocks.Polyculture] = 0  # disabled to ensure consistent test results
    config_set_unlocks(all_unlocks)
    resources = {x: 10**9 for x in Items}
    config_set_items(resources)
    set_world_size(size)
