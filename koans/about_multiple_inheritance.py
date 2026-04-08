#!/usr/bin/env python
# -*- coding: utf-8 -*-

#
# Slightly based on AboutModules in the Ruby Koans
#

from runner.koan import *

class AboutMultipleInheritance(Koan):
    class Nameable:
        def __init__(self):
            self._name = None

        def set_name(self, new_name):
            pass

        def here(self):
            pass

    class Animal:
        def legs(self):
            pass

        def can_climb_walls(self):
            pass

        def here(self):
            pass

    class Pig(Animal):
        def __init__(self):
            super().__init__()
            self._name = "Jasper"

        @property
        def name(self):
            pass

        def speak(self):
            pass

        def color(self):
            pass

        def here(self):
            pass

    class Spider(Animal):
        def __init__(self):
            super().__init__()
            self._name = "Boris"

        def can_climb_walls(self):
            pass

        def legs(self):
            pass

        def color(self):
            pass

        def here(self):
            pass

    class Spiderpig(Pig, Spider, Nameable):
        def __init__(self):
            super(AboutMultipleInheritance.Pig, self).__init__()
            super(AboutMultipleInheritance.Nameable, self).__init__()
            self._name = "Jeff"

        def speak(self):
            pass

        def here(self):
            pass

    #
    # Hierarchy:
    #               Animal
    #              /     \
    #            Pig   Spider  Nameable
    #              \      |      /
    #                 Spiderpig
    #
    # ------------------------------------------------------------------

    def test_normal_methods_are_available_in_the_object(self):
        pass

    def test_base_class_methods_are_also_available_in_the_object(self):
        pass

    def test_base_class_methods_can_affect_instance_variables_in_the_object(self):
        pass

    def test_left_hand_side_inheritance_tends_to_be_higher_priority(self):
        pass

    def test_super_class_methods_are_higher_priority_than_super_super_classes(self):
        pass

    def test_we_can_inspect_the_method_resolution_order(self):
        #
        # MRO = Method Resolution Order
        #
        pass

    def test_confirm_the_mro_controls_the_calling_order(self):
        pass

        # Hang on a minute?!? That last class name might be a super class of
        # the 'jeff' object, but its hardly a superclass of Pig, is it?
        #
        # To avoid confusion it may help to think of super() as next_mro().
