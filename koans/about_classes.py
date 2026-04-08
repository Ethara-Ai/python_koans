#!/usr/bin/env python
# -*- coding: utf-8 -*-

from runner.koan import *


class AboutClasses(Koan):
    class Dog:
        "Dogs need regular walkies. Never, ever let them drive."

    def test_instances_of_classes_can_be_created_adding_parentheses(self):
        # NOTE: The .__name__ attribute will convert the class
        # into a string value.
        pass

    def test_classes_have_docstrings(self):
        pass

    # ------------------------------------------------------------------

    class Dog2:
        def __init__(self):
            self._name = 'Paul'

        def set_name(self, a_name):
            pass

    def test_init_method_is_the_constructor(self):
        pass

    def test_private_attributes_are_not_really_private(self):
        pass
        # The _ prefix in _name implies private ownership, but nothing is truly
        # private in Python.

    def test_you_can_also_access_the_value_out_using_getattr_and_dict(self):
        pass
        # Yes, this works here, but don't rely on the __dict__ object! Some
        # class implementations use optimization which result in __dict__ not
        # showing everything.

    # ------------------------------------------------------------------

    class Dog3:
        def __init__(self):
            self._name = None

        def set_name(self, a_name):
            pass

        def get_name(self):
            pass

        name = property(get_name, set_name)

    def test_that_name_can_be_read_as_a_property(self):
        pass

    # ------------------------------------------------------------------

    class Dog4:
        def __init__(self):
            self._name = None

        @property
        def name(self):
            pass

        @name.setter
        def name(self, a_name):
            pass

    def test_creating_properties_with_decorators_is_slightly_easier(self):
        pass

    # ------------------------------------------------------------------

    class Dog5:
        def __init__(self, initial_name):
            self._name = initial_name

        @property
        def name(self):
            pass

    def test_init_provides_initial_values_for_instance_variables(self):
        pass

    def test_args_must_match_init(self):
        pass

        # THINK ABOUT IT:
        # Why is this so?

    def test_different_objects_have_different_instance_variables(self):
        pass

    # ------------------------------------------------------------------

    class Dog6:
        def __init__(self, initial_name):
            self._name = initial_name

        def get_self(self):
            pass

        def __str__(self):
            #
            # Implement this!
            #
            return __

        def __repr__(self):
            return "<Dog named '" + self._name + "'>"

    def test_inside_a_method_self_refers_to_the_containing_object(self):
        pass

    def test_str_provides_a_string_version_of_the_object(self):
        pass

    def test_str_is_used_explicitly_in_string_interpolation(self):
        pass

    def test_repr_provides_a_more_complete_string_version(self):
        pass

    def test_all_objects_support_str_and_repr(self):
        pass
