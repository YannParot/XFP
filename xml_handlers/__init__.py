#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: __init__.py
Description: Combine all handlers in one for easier import
Author: Yann PAROT / IRAP
Date: 09/03/2026

Copyright (C) 2021-2030 Yann PAROT, IRAP Toulouse.

Opal Kelly XFP Builder is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.

---------------------------------------------------------------------------------

yann.parot@cnrs.fr

---------------------------------------------------------------------------------
"""

# =============================================================================
# Third party import
# =============================================================================

from . import string_handler
from . import integer_handler
from . import float_handler
from . import tuple2i_handler
from . import options_handler
from . import keys_handler
from . import triggers_handler

# =============================================================================
# GLOBAL VARIABLES
# =============================================================================
ALL_HANDLERS = [

    string_handler,
    integer_handler,
    float_handler,
    tuple2i_handler,
    options_handler,
    keys_handler,
    triggers_handler
]