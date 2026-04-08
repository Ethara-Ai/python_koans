#!/usr/bin/env python
# -*- coding: utf-8 -*-

from runner.koan import *

from . import jims
from . import joes

counter = 0 # Global

class AboutScope(Koan):
    #
    # NOTE:
    #   Look in jims.py and joes.py to see definitions of Dog used
    #   for this set of tests
    #

    def test_dog_is_not_available_in_the_current_scope(self):
        pass

    def test_you_can_reference_nested_classes_using_the_scope_operator(self):
        pass

    # ------------------------------------------------------------------

    class str:
        pass

    def test_bare_bones_class_names_do_not_assume_the_current_scope(self):
        pass

    def test_nested_string_is_not_the_same_as_the_system_string(self):
        pass

    def test_str_without_self_prefix_stays_in_the_global_scope(self):
        pass

    # ------------------------------------------------------------------

    PI = 3.1416

    def test_constants_are_defined_with_an_initial_uppercase_letter(self):
        pass
        # Note, floating point numbers in python are not precise.
        # assertAlmostEqual will check that it is 'close enough'

    def test_constants_are_assumed_by_convention_only(self):
        pass
        # There aren't any real constants in python. Its up to the developer
        # to keep to the convention and not modify them.

    # ------------------------------------------------------------------

    def increment_using_local_counter(self, counter):
        pass

    def increment_using_global_counter(self):
        pass

    def test_incrementing_with_local_counter(self):
        pass

    def test_incrementing_with_global_counter(self):
        pass

    # ------------------------------------------------------------------

    def local_access(self):
        pass

    def nonlocal_access(self):
        pass

    def test_getting_something_locally(self):
        pass

    def test_getting_something_nonlocally(self):
        pass

    # ------------------------------------------------------------------

    global deadly_bingo
    deadly_bingo = [4, 8, 15, 16, 23, 42]

    def test_global_attributes_can_be_created_in_the_middle_of_a_class(self):
        pass
