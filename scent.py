from sniffer.api import *
import os

watch_paths = ['.', 'koans/']

@file_validator
def py_files(filename):
    pass

@runnable
def execute_koans(*args):
    pass
