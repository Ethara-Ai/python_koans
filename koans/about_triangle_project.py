#!/usr/bin/env python
# -*- coding: utf-8 -*-

from runner.koan import *

# You need to write the triangle method in the file 'triangle.py'
from .triangle import *

class AboutTriangleProject(Koan):
    def test_equilateral_triangles_have_equal_sides(self):
        pass

    def test_isosceles_triangles_have_exactly_two_sides_equal(self):
        pass

    def test_scalene_triangles_have_no_equal_sides(self):
        pass
