#!/usr/bin/env python
# -*- coding: utf-8 -*-

from runner.koan import *

class AboutIteration(Koan):

    def test_iterators_are_a_type(self):
        pass

    def test_iterating_with_next(self):
        pass

    # ------------------------------------------------------------------

    def add_ten(self, item):
        pass

    def test_map_transforms_elements_of_a_list(self):
        pass

        # Note, iterator methods actually return objects of iter type in
        # python 3. In python 2 map() would give you a list.

    def test_filter_selects_certain_items_from_a_list(self):
        pass

    def test_filter_returns_all_items_matching_criterion(self):
        pass

    # ------------------------------------------------------------------

    def add(self,accum,item):
        pass

    def multiply(self,accum,item):
        pass

    def test_reduce_will_blow_your_mind(self):
        pass

        # Extra Credit:
        # Describe in your own words what reduce does.

    # ------------------------------------------------------------------

    def test_use_pass_for_iterations_with_no_body(self):
        pass

    # ------------------------------------------------------------------

    def test_all_iteration_methods_work_on_any_sequence_not_just_lists(self):
        # Ranges are an iterable sequence
        pass

    def test_lines_in_a_file_are_iterable_sequences_too(self):
        pass
