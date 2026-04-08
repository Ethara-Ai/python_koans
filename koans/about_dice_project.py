#!/usr/bin/env python
# -*- coding: utf-8 -*-

from runner.koan import *

import random

class DiceSet:
    def __init__(self):
        self._values = None

    @property
    def values(self):
        pass

    def roll(self, n):
        # Needs implementing!
        # Tip: random.randint(min, max) can be used to generate random numbers
        pass

class AboutDiceProject(Koan):
    def test_can_create_a_dice_set(self):
        pass

    def test_rolling_the_dice_returns_a_set_of_integers_between_1_and_6(self):
        pass

    def test_dice_values_do_not_change_unless_explicitly_rolled(self):
        pass

    def test_dice_values_should_change_between_rolls(self):
        pass

        # THINK ABOUT IT:
        #
        # If the rolls are random, then it is possible (although not
        # likely) that two consecutive rolls are equal.  What would be a
        # better way to test this?

    def test_you_can_roll_different_numbers_of_dice(self):
        pass
