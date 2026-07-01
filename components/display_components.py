#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: display_components.py
Description: XFP display components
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
# Classe OkStaticText
# =============================================================================
class OkStaticText(BaseComponent):
    component_type = "okStaticText"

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
            default="Static Text",
            required=True
        )  

        ]

# =============================================================================
# Classe OkStaticBox
# =============================================================================
class OkStaticBox(BaseComponent):
    component_type = "okStaticBox"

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
            default="Static Box",
            required=True
        )  

        ]    
# =============================================================================
# Classe OkLED
# =============================================================================
class OkLED(BaseComponent):
    component_type = "okLED"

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
            default="LED display",
            required=True,
            xml_attributes={"align": "bottom"}
        ),
        
        PropertyDef(
            name="tooltip",
            xml_type=XMLType.STRING,
            default="",
            required=False
        ),
        
        PropertyDef(
            name="endpoint",
            xml_type=XMLType.STRING,
            default="0x20",
            required=True
        ),
        
        PropertyDef(
            name="bit",
            xml_type=XMLType.INTEGER,
            default=0,
            required=True
        ),
        
        PropertyDef(
            name="color",
            xml_type=XMLType.STRING,
            default="#FF0000",
            required=True
        ),
        
        PropertyDef(
            name="style",
            xml_type=XMLType.STRING,
            default="ROUND",
            required=True
        )

        ]


# =============================================================================
# Classe OkHex
# =============================================================================
class OkHex(BaseComponent):
    component_type = "okHex"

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
            default="LED display",
            required=True,
        ),
        
        PropertyDef(
            name="tooltip",
            xml_type=XMLType.STRING,
            default="",
            required=False
        ),
        
        PropertyDef(
            name="endpoint",
            xml_type=XMLType.STRING,
            default="0x20",
            required=True
        ),
        
        PropertyDef(
            name="bit",
            xml_type=XMLType.INTEGER,
            default=0,
            required=True
        ),
        
        PropertyDef(
            name="color",
            xml_type=XMLType.STRING,
            default="#FF0000",
            required=True
        )
        ]


# =============================================================================
# Classe OkGauge
# =============================================================================
class OkGauge(BaseComponent):
    component_type = "okGauge"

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
            name="tooltip",
            xml_type=XMLType.STRING,
            default="",
            required=False
        ),
        
        PropertyDef(
            name="style",
            xml_type=XMLType.STRING,
            default="HORIZONTAL",
            required=False
        ),
        
        PropertyDef(
            name="endpoint",
            xml_type=XMLType.STRING,
            default="0x20",
            required=True
        ),
        
        PropertyDef(
            name="bit",
            xml_type=XMLType.INTEGER,
            default=0,
            required=True
        ),
        
        PropertyDef(
            name="range",
            xml_type=XMLType.INTEGER,
            default=100,
            required=True
        )
        ]
    

# =============================================================================
# Classe OkDigitDisplay
# =============================================================================
class OkDigitDisplay(BaseComponent):
    component_type = "okDigitDisplay"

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
            name="tooltip",
            xml_type=XMLType.STRING,
            default="",
            required=False
        ),
        
        PropertyDef(
            name="endpoint",
            xml_type=XMLType.STRING,
            default="0x20",
            required=True
        ),
        
        PropertyDef(
            name="bit",
            xml_type=XMLType.INTEGER,
            default=0,
            required=True
        ),
        
        PropertyDef(
            name="maxvalue",
            xml_type=XMLType.INTEGER,
            default=2**16,
            required=True
        ),
        
        PropertyDef(
            name="radix",
            xml_type=XMLType.INTEGER,
            default=10,
            required=True
        ),
        
        ]