#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: key_item.py
Description: Dataclasses utilisée pour représenter du xml keys des 
             propriétés d'un keypanel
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
from enum import Enum


# =============================================================================
# ENUM POUR REPRÉSENTER LE Type d'event
# =============================================================================
class KeyEventType(Enum):
    PRESS = "KeyButton"
    TOGGLE = "KeyToggle"    
    TRIGGER = "KeyTrigger"

# =============================================================================
# CLASSE POUR REPRÉSENTER LE XML D'UN OKKEYPANEL
# =============================================================================
@dataclass
class KeyItem:

    event_type: KeyEventType = KeyEventType.PRESS
    
    uptag: bool = False
    
    keycode: str = "KEY_UP"

    endpoint: str = "0x20"
    
    bit: int = 0