#!/usr/bin/env python
# -*- coding: utf-8 -*-

from runner.koan import *

def function():
    pass

def function2():
    pass

class Class:
    def method(self):
        pass

class AboutMethodBindings(Koan):
    def test_methods_are_bound_to_an_object(self):
        pass

    def test_methods_are_also_bound_to_a_function(self):
        pass

    def test_functions_have_attributes(self):
        pass

    def test_methods_have_different_attributes(self):
        pass

    def test_setting_attributes_on_an_unbound_function(self):
        pass

    def test_setting_attributes_on_a_bound_method_directly(self):
        pass

    def test_setting_attributes_on_methods_by_accessing_the_inner_function(self):
        pass

    def test_functions_can_have_inner_functions(self):
        pass

    def test_inner_functions_are_unbound(self):
        pass

    # ------------------------------------------------------------------

    class BoundClass:
        def __get__(self, obj, cls):
            return (self, obj, cls)

    binding = BoundClass()

    def test_get_descriptor_resolves_attribute_binding(self):
        pass

    # ------------------------------------------------------------------

    class SuperColor:
        def __init__(self):
            self.choice = None

        def __set__(self, obj, val):
            self.choice = val

    color = SuperColor()

    def test_set_descriptor_changes_behavior_of_attribute_assignment(self):
        pass

