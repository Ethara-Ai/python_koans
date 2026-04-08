#!/usr/bin/env python
# -*- coding: utf-8 -*-

# Project: Create a Proxy Class
#
# In this assignment, create a proxy class (one is started for you
# below).  You should be able to initialize the proxy object with any
# object.  Any attributes called on the proxy object should be forwarded
# to the target object.  As each attribute call is sent, the proxy should
# record the name of the attribute sent.
#
# The proxy class is started for you.  You will need to add a method
# missing handler and any other supporting methods.  The specification
# of the Proxy class is given in the AboutProxyObjectProject koan.

# Note: This is a bit trickier than its Ruby Koans counterpart, but you
# can do it!

from runner.koan import *

class Proxy:
    def __init__(self, target_object):
        # WRITE CODE HERE

        #initialize '_obj' attribute last. Trust me on this!
        self._obj = target_object

    # WRITE CODE HERE

# The proxy object should pass the following Koan:
#
class AboutProxyObjectProject(Koan):
    def test_proxy_method_returns_wrapped_object(self):
        # NOTE: The Television class is defined below
        pass

    def test_tv_methods_still_perform_their_function(self):
        pass

    def test_proxy_records_messages_sent_to_tv(self):
        pass

    def test_proxy_handles_invalid_messages(self):
        pass


    def test_proxy_reports_methods_have_been_called(self):
        pass

    def test_proxy_counts_method_calls(self):
        pass

    def test_proxy_can_record_more_than_just_tv_objects(self):
        pass

# ====================================================================
# The following code is to support the testing of the Proxy class.  No
# changes should be necessary to anything below this comment.

# Example class using in the proxy testing above.
class Television:
    def __init__(self):
        self._channel = None
        self._power = None

    @property
    def channel(self):
        pass

    @channel.setter
    def channel(self, value):
        pass

    def power(self):
        pass

    def is_on(self):
        pass

# Tests for the Television class.  All of theses tests should pass.
class TelevisionTest(Koan):
    def test_it_turns_on(self):
        pass

    def test_it_also_turns_off(self):
        pass

    def test_edge_case_on_off(self):
        pass

    def test_can_set_the_channel(self):
        pass
