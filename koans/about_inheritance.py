#!/usr/bin/env python
# -*- coding: utf-8 -*-

from runner.koan import *

class AboutInheritance(Koan):
    class Dog:
        def __init__(self, name):
            self._name = name

        @property
        def name(self):
            pass

        def bark(self):
            pass

    class Chihuahua(Dog):
        def wag(self):
            pass

        def bark(self):
            pass

    def test_subclasses_have_the_parent_as_an_ancestor(self):
        pass

    def test_all_classes_in_python_3_ultimately_inherit_from_object_class(self):
        pass

        # Note: This isn't the case in Python 2. In that version you have
        # to inherit from a built in class or object explicitly

    def test_instances_inherit_behavior_from_parent_class(self):
        pass

    def test_subclasses_add_new_behavior(self):
        pass

    def test_subclasses_can_modify_existing_behavior(self):
        pass

    # ------------------------------------------------------------------

    class BullDog(Dog):
        def bark(self):
            pass
            # Note, super() is much simpler to use in Python 3!

    def test_subclasses_can_invoke_parent_behavior_via_super(self):
        pass

    # ------------------------------------------------------------------

    class GreatDane(Dog):
        def growl(self):
            pass

    def test_super_works_across_methods(self):
        pass

    # ---------------------------------------------------------

    class Pug(Dog):
        def __init__(self, name):
            pass

    class Greyhound(Dog):
        def __init__(self, name):
            super().__init__(name)

    def test_base_init_does_not_get_called_automatically(self):
        pass

    def test_base_init_has_to_be_called_explicitly(self):
        pass
