#!/usr/bin/env python
# -*- coding: utf-8 -*-

from runner.koan import *

class AboutExceptions(Koan):

    class MySpecialError(RuntimeError):
        pass

    def test_exceptions_inherit_from_exception(self):
        pass

    def test_try_clause(self):
        pass

    def test_raising_a_specific_error(self):
        pass

    def test_else_clause(self):
        pass


    def test_finally_clause(self):
        pass
