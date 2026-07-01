#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: key_components.py
Description: XFP keyboard components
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
# Local import
# =============================================================================
from core.base_component import BaseComponent
from core.property_def import PropertyDef
from core.xml_types import XMLType
from models.key_item import KeyItem


# =============================================================================
# Classe OkKeyPanel
# =============================================================================
class OkKeyPanel(BaseComponent):
    component_type = "okKeyPanel"

    schema = [
        
        PropertyDef(
            name="position",
            xml_type=XMLType.TUPLE2I,
            default=(0, 0),
            required=True
        ),
            
        PropertyDef(
            name="size",
            xml_type=XMLType.TUPLE2I,
            default=(60, 20),
            required=True
        ),
        
        PropertyDef(
            name="label",
            xml_type=XMLType.STRING,
            default="Label",
            required=True
        ),
        
        PropertyDef(
            name="color",
            xml_type=XMLType.STRING,
            default="#FF0000",
            required=True
        ),
        
        PropertyDef(
            name="keys",
            xml_type=XMLType.KEYS,
            default=[],
            required=True
        )

        ]
    
    @property
    def keys(self):
        return self["keys"]
    
    def add_key(self, event_type,keycode,endpoint,bit,uptag = False ):
        self["keys"].append(KeyItem(
                                    event_type = event_type,
                                    keycode = keycode,
                                    endpoint = endpoint,
                                    bit = bit,
                                    uptag = uptag
                                    ))
        
    def remove_key(self,index):
        del self["keys"][index]
        
    def clear_keys(self):
        self["keys"].clear()