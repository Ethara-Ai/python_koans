#!/usr/bin/env python
# -*- coding: utf-8 -*-

import unittest
import re
import sys
import os
import glob

from . import helper
from .mockable_test_result import MockableTestResult
from runner import path_to_enlightenment

from libs.colorama import init, Fore, Style
init() # init colorama

class Sensei(MockableTestResult):
    def __init__(self, stream):
        unittest.TestResult.__init__(self)
        self.stream = stream
        self.prevTestClassName = None
        self.tests = path_to_enlightenment.koans()
        self.pass_count = 0
        self.lesson_pass_count  = 0
        self.all_lessons = None

    def startTest(self, test):
        pass

    def addSuccess(self, test):
        pass

    def addError(self, test, err):
        # Having 1 list for errors and 1 list for failures would mess with
        # the error sequence
        pass

    def passesCount(self):
        pass

    def addFailure(self, test, err):
        pass

    def sortFailures(self, testClassName):
        pass

    def firstFailure(self):
        pass

    def learn(self):
        pass

    def errorReport(self):
        pass

    def scrapeAssertionError(self, err):
        pass

    def scrapeInterestingStackDump(self, err):
        pass

    def report_progress(self):
        pass

    def report_remaining(self):
        pass

    # Hat's tip to Tim Peters for the zen statements from The 'Zen
    # of Python' (http://www.python.org/dev/peps/pep-0020/)
    #
    # Also a hat's tip to Ara T. Howard for the zen statements from his
    # metakoans Ruby Quiz (http://rubyquiz.com/quiz67.html) and
    # Edgecase's later permutation in the Ruby Koans
    def say_something_zenlike(self):
        pass

    def total_lessons(self):
        pass

    def total_koans(self):
        pass

    def filter_all_lessons(self):
        pass
