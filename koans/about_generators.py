#!/usr/bin/env python
# -*- coding: utf-8 -*-

#
# Written in place of AboutBlocks in the Ruby Koans
#
# Note: Both blocks and generators use a yield keyword, but they behave
# a lot differently
#

from runner.koan import *

class AboutGenerators(Koan):

    def test_generating_values_on_the_fly(self):
        pass

    def test_generators_are_different_to_list_comprehensions(self):
        pass

        # Both list comprehensions and generators can be iterated though. However, a generator
        # function is only called on the first iteration. The values are generated on the fly
        # instead of stored.
        #
        # Generators are more memory friendly, but less versatile

    def test_generator_expressions_are_a_one_shot_deal(self):
        pass

    # ------------------------------------------------------------------

    def simple_generator_method(self):
        pass

    def test_generator_method_will_yield_values_during_iteration(self):
        pass

    def test_generators_can_be_manually_iterated_and_closed(self):
        pass

    # ------------------------------------------------------------------

    def square_me(self, seq):
        pass

    def test_generator_method_with_parameter(self):
        pass

    # ------------------------------------------------------------------

    def sum_it(self, seq):
        pass

    def test_generator_keeps_track_of_local_variables(self):
        pass

    # ------------------------------------------------------------------

    def coroutine(self):
        pass

    def test_generators_can_act_as_coroutines(self):
        pass

    def test_before_sending_a_value_to_a_generator_next_must_be_called(self):
        pass

    # ------------------------------------------------------------------

    def yield_tester(self):
        pass

    def test_generators_can_see_if_they_have_been_called_with_a_value(self):
        pass

    def test_send_none_is_equivalent_to_next(self):
        pass
