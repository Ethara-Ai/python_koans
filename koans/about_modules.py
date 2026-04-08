#!/usr/bin/env python
# -*- coding: utf-8 -*-

#
# This is very different to AboutModules in Ruby Koans
# Our AboutMultipleInheritance class is a little more comparable
#

from runner.koan import *

from .another_local_module import *
from .local_module_with_all_defined import *


class AboutModules(Koan):
    def test_importing_other_python_scripts_as_modules(self):
        pass

    def test_importing_attributes_from_classes_using_from_keyword(self):
        pass

    def test_we_can_import_multiple_items_at_once(self):
        pass

    def test_importing_all_module_attributes_at_once(self):
        """
        importing all attributes at once is done like so:
            from .another_local_module import *
        The import wildcard cannot be used from within classes or functions.
        """
        pass

    def test_modules_hide_attributes_prefixed_by_underscores(self):
        pass

    def test_private_attributes_are_still_accessible_in_modules(self):
        pass
        # module level attribute hiding doesn't affect class attributes
        # (unless the class itself is hidden).

    def test_a_module_can_limit_wildcard_imports(self):
        """
        Examine results of:
            from .local_module_with_all_defined import *
        """
        pass
