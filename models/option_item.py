#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: option_item.py
Description: Dataclasse utilisée pour représenter le xml options des combobox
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
from dataclasses import dataclass

# =============================================================================
# CLASSE POUR REPRÉSENTER LE XML D'UNE COMBOBOX
# =============================================================================
@dataclass
class OptionItem:

    value: int

    text: str
    