#!/usr/bin/env python
# -*- coding: utf-8 -*-

from runner.koan import *

class AboutDeletingObjects(Koan):
    def test_del_can_remove_slices(self):
        pass

    def test_del_can_remove_entire_lists(self):
        pass

    # ====================================================================

    class ClosingSale:
        def __init__(self):
            self.hamsters = 7
            self.zebras = 84

        def cameras(self):
            pass

        def toilet_brushes(self):
            pass

        def jellies(self):
            pass

    def test_del_can_remove_attributes(self):
        pass

    # ====================================================================

    class ClintEastwood:
        def __init__(self):
            self._name = None

        def get_name(self):
            pass

        def set_name(self, name):
            pass

        def del_name(self):
            pass

        name = property(get_name, set_name, del_name, \
            "Mr Eastwood's current alias")

    def test_del_works_with_properties(self):
        pass


    # ====================================================================

    class Prisoner:
        def __init__(self):
            self._name = None

        @property
        def name(self):
            pass

        @name.setter
        def name(self, name):
            pass

        @name.deleter
        def name(self):
            pass

    def test_another_way_to_make_a_deletable_property(self):
        pass

    # ====================================================================

    class MoreOrganisedClosingSale(ClosingSale):
        def __init__(self):
            self.last_deletion = None
            super().__init__()

        def __delattr__(self, attr_name):
            self.last_deletion = attr_name

    def tests_del_can_be_overriden(self):
        pass
