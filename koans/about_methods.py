#!/usr/bin/env python
# -*- coding: utf-8 -*-

#
# Partially based on AboutMethods in the Ruby Koans
#

from runner.koan import *

def my_global_function(a,b):
    pass

class AboutMethods(Koan):
    def test_calling_a_global_function(self):
        pass

    # NOTE: Wrong number of arguments is not a SYNTAX error, but a
    # runtime error.
    def test_calling_functions_with_wrong_number_of_arguments(self):
        pass

    # ------------------------------------------------------------------

    def pointless_method(self, a, b):
        pass

    def test_which_does_not_return_anything(self):
        pass
        # Notice that methods accessed from class scope do not require
        # you to pass the first "self" argument?

    # ------------------------------------------------------------------

    def method_with_defaults(self, a, b='default_value'):
        pass

    def test_calling_with_default_values(self):
        pass

    # ------------------------------------------------------------------

    def method_with_var_args(self, *args):
        pass

    def test_calling_with_variable_arguments(self):
        pass

    # ------------------------------------------------------------------

    def function_with_the_same_name(self, a, b):
        pass

    def test_functions_without_self_arg_are_global_functions(self):
        pass

    def test_calling_methods_in_same_class_with_explicit_receiver(self):
        pass

    # ------------------------------------------------------------------

    def another_method_with_the_same_name(self):
        pass

    link_to_overlapped_method = another_method_with_the_same_name

    def another_method_with_the_same_name(self):
        pass

    def test_that_old_methods_are_hidden_by_redefinitions(self):
        pass

    def test_that_overlapped_method_is_still_there(self):
        pass

    # ------------------------------------------------------------------

    def empty_method(self):
        pass

    def test_methods_that_do_nothing_need_to_use_pass_as_a_filler(self):
        pass

    def test_pass_does_nothing_at_all(self):
        "You"
        pass

    # ------------------------------------------------------------------

    pass

    def test_no_indentation_required_for_one_line_statement_bodies(self):
        pass

    # ------------------------------------------------------------------

    def method_with_documentation(self):
        "A string placed at the beginning of a function is used for documentation"
        pass

    def test_the_documentation_can_be_viewed_with_the_doc_method(self):
        pass

    # ------------------------------------------------------------------

    class Dog:
        def name(self):
            pass

        def _tail(self):
            # Prefixing a method with an underscore implies private scope
            pass

        def __password(self):
            pass

    def test_calling_methods_in_other_objects(self):
        pass

    def test_private_access_is_implied_but_not_enforced(self):
        pass

    def test_attributes_with_double_underscore_prefixes_are_subject_to_name_mangling(self):
        pass

        # Name mangling exists to avoid name clash issues when subclassing.
        # It is not for providing effective access protection
