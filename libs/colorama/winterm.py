# Copyright Jonathan Hartley 2013. BSD 3-Clause license, see LICENSE file.
from . import win32


# from wincon.h
class WinColor(object):
    BLACK   = 0
    BLUE    = 1
    GREEN   = 2
    CYAN    = 3
    RED     = 4
    MAGENTA = 5
    YELLOW  = 6
    GREY    = 7

# from wincon.h
class WinStyle(object):
    NORMAL = 0x00 # dim text, dim background
    BRIGHT = 0x08 # bright text, dim background


class WinTerm(object):

    def __init__(self):
        self._default = win32.GetConsoleScreenBufferInfo(win32.STDOUT).wAttributes
        self.set_attrs(self._default)
        self._default_fore = self._fore
        self._default_back = self._back
        self._default_style = self._style

    def get_attrs(self):
        pass

    def set_attrs(self, value):
        pass

    def reset_all(self, on_stderr=None):
        pass

    def fore(self, fore=None, on_stderr=False):
        pass

    def back(self, back=None, on_stderr=False):
        pass

    def style(self, style=None, on_stderr=False):
        pass

    def set_console(self, attrs=None, on_stderr=False):
        pass

    def get_position(self, handle):
        pass
    
    def set_cursor_position(self, position=None, on_stderr=False):
        pass

    def cursor_up(self, num_rows=0, on_stderr=False):
        pass

    def erase_data(self, mode=0, on_stderr=False):
        # 0 (or None) should clear from the cursor to the end of the screen.
        # 1 should clear from the cursor to the beginning of the screen.
        # 2 should clear the entire screen. (And maybe move cursor to (1,1)?)
        #
        # At the moment, I only support mode 2. From looking at the API, it
        #    should be possible to calculate a different number of bytes to clear,
        #    and to do so relative to the cursor position.
        pass
