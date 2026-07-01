#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: panel_component.py
Description: panel component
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


# =============================================================================
# Classe OkPushButton
# =============================================================================
class OkPanel(BaseComponent):
    
    component_type = "okPanel"

    schema = [

        PropertyDef(
            "title",
            XMLType.STRING
        ),

        PropertyDef(
            "size",
            XMLType.TUPLE2I
        )
    ]
    
    def __init__(self, **kwargs):

        super().__init__(**kwargs)

        self.xml_name = "" #nom donné dans le xml lors de l'export: panel1,panel2,...
        
    @property
    def xml_attributes(self):
        return {"name": self.xml_name}
    
    def deserialize_xml_attributes(self, attributes):
        self.xml_name = attributes.get("name","")
