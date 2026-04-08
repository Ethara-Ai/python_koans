#!/usr/bin/env python
# -*- coding: utf-8 -*-

from runner.koan import *


class AboutDecoratingWithFunctions(Koan):
    def addcowbell(fn):
        pass

    @addcowbell
    def mediocre_song(self):
        pass

    def test_decorators_can_modify_a_function(self):
        pass

    # ------------------------------------------------------------------

    def xmltag(fn):
        pass

    @xmltag
    def render_tag(self, name):
        pass

    def test_decorators_can_change_a_function_output(self):
        pass
