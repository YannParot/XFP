#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: xml_types.py
Description: List all the types that can be use in XFP tags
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
from enum import Enum

# =============================================================================
# ENUM POUR DEFINIR LES TYPES XML (Nouvelle version)
# =============================================================================
class XMLType(Enum):
    #Basiques
    STRING = "string"
    INTEGER = "integer"
    FLOAT = "float"
    #tuples
    TUPLE2I = "tuple2i"
    #options de combobox
    OPTIONS = "options"
    #Keys de okKeyPanel
    KEYS = "keys"
    #Trigger
    TRIGGER = "trigger"