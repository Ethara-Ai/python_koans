#!/usr/bin/env python
# -*- coding: utf-8 -*-

#
# Based on AboutClassMethods in the Ruby Koans
#

from runner.koan import *

class AboutClassAttributes(Koan):
    class Dog:
        pass

    def test_objects_are_objects(self):
        pass

    def test_classes_are_types(self):
        pass

    def test_classes_are_objects_too(self):
        pass

    def test_objects_have_methods(self):
        pass

    def test_classes_have_methods(self):
        pass

    def test_creating_objects_without_defining_a_class(self):
        pass

    def test_defining_attributes_on_individual_objects(self):
        pass

    def test_defining_functions_on_individual_objects(self):
        pass

    def test_other_objects_are_not_affected_by_these_singleton_functions(self):
        pass

    # ------------------------------------------------------------------

    class Dog2:
        def wag(self):
            pass

        def bark(self):
            pass

        def growl(self):
            pass

        @staticmethod
        def bark():
            pass

        @classmethod
        def growl(cls):
            pass

    def test_since_classes_are_objects_you_can_define_singleton_methods_on_them_too(self):
        pass

    def test_classmethods_are_not_independent_of_instance_methods(self):
        pass

    def test_staticmethods_are_unbound_functions_housed_in_a_class(self):
        pass

    def test_staticmethods_also_overshadow_instance_methods(self):
        pass

    # ------------------------------------------------------------------

    class Dog3:
        def __init__(self):
            self._name = None

        def get_name_from_instance(self):
            pass

        def set_name_from_instance(self, name):
            pass

        @classmethod
        def get_name(cls):
            pass

        @classmethod
        def set_name(cls, name):
            pass

        name = property(get_name, set_name)
        name_from_instance = property(get_name_from_instance, set_name_from_instance)

    def test_classmethods_can_not_be_used_as_properties(self):
        pass

    def test_classes_and_instances_do_not_share_instance_attributes(self):
        pass

    def test_classes_and_instances_do_share_class_attributes(self):
        pass

    # ------------------------------------------------------------------

    class Dog4:
        def a_class_method(cls):
            pass

        def a_static_method():
            pass

        a_class_method = classmethod(a_class_method)
        a_static_method = staticmethod(a_static_method)

    def test_you_can_define_class_methods_without_using_a_decorator(self):
        pass

    def test_you_can_define_static_methods_without_using_a_decorator(self):
        pass

    # ------------------------------------------------------------------

    def test_heres_an_easy_way_to_explicitly_call_class_methods_from_instance_methods(self):
        pass
