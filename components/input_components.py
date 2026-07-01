#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: input_components.py
Description: XFP input components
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
class OkPushbutton(BaseComponent):
    component_type = "okPushbutton"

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
            default="",
            required=True
        ),
        
        PropertyDef(
            name="tooltip",
            xml_type=XMLType.STRING,
            default="",
            required=True
        ),

        PropertyDef(
            name="endpoint",
            xml_type=XMLType.STRING,
            default="0x00",
            required=True
        ),

        PropertyDef(
            name="bit",
            xml_type=XMLType.INTEGER,
            default=0,
            required=True
        )
    ]
 
# =============================================================================
# Classe OkToggleButton
# =============================================================================
class OkToggleButton(BaseComponent):
    component_type = "OkToggleButton"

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
            default="",
            required=True
        ),
        
        PropertyDef(
            name="tooltip",
            xml_type=XMLType.STRING,
            default="",
            required=True
        ),

        PropertyDef(
            name="endpoint",
            xml_type=XMLType.STRING,
            default="0x00",
            required=True
        ),

        PropertyDef(
            name="bit",
            xml_type=XMLType.INTEGER,
            default=0,
            required=True
        )
    ]
    
# =============================================================================
# Classe OkToggleCheck
# =============================================================================
class OkToggleCheck(BaseComponent):
    component_type = "OkToggleCheck"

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
            default="",
            required=True
        ),
        
        PropertyDef(
            name="tooltip",
            xml_type=XMLType.STRING,
            default="",
            required=True
        ),

        PropertyDef(
            name="endpoint",
            xml_type=XMLType.STRING,
            default="0x00",
            required=True
        ),

        PropertyDef(
            name="bit",
            xml_type=XMLType.INTEGER,
            default=0,
            required=True
        )
    ]
    
# =============================================================================
# Classe OkSlider
# =============================================================================    
class OkSlider(BaseComponent):
    
    component_type = "OkSlider"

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
            default="",
            required=True
        ),
        
        PropertyDef(
            name="tooltip",
            xml_type=XMLType.STRING,
            default="",
            required=True
        ),

        PropertyDef(
            name="endpoint",
            xml_type=XMLType.STRING,
            default="0x00",
            required=True
        ),

        PropertyDef(
            name="bit",
            xml_type=XMLType.INTEGER,
            default=0,
            required=True
        ),
        
        PropertyDef(
            name="minvalue",
            xml_type=XMLType.INTEGER,
            default=0,
            required=True
        ),
        
        PropertyDef(
            name="maxvalue",
            xml_type=XMLType.INTEGER,
            default=255,
            required=True
        ),
        
        PropertyDef(
            name="value",
            xml_type=XMLType.INTEGER,
            default=0,
            required=True
        ),
        
        PropertyDef(
            name="style",
            xml_type=XMLType.STRING,
            default=0,
            required=True
        )
    ]

# =============================================================================
# Classe OkDigitEntry
# =============================================================================
class OkDigitEntry(BaseComponent):
    
    component_type = "OkDigitEntry"
    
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
            required=True
        ),
    
        PropertyDef(
            name="endpoint",
            xml_type=XMLType.STRING,
            default="0x00",
            required=True
        ),
    
        PropertyDef(
            name="bit",
            xml_type=XMLType.INTEGER,
            default=0,
            required=True
        ),
        
        PropertyDef(
            name="minvalue",
            xml_type=XMLType.INTEGER,
            default=0,
            required=True
        ),
        
        PropertyDef(
            name="maxvalue",
            xml_type=XMLType.INTEGER,
            default=2147483647,
            required=True
        ),
        
        PropertyDef(
            name="prescale",
            xml_type=XMLType.FLOAT,
            default=1,
            required=True
        ),
        
        PropertyDef(
            name="radix",
            xml_type=XMLType.INTEGER,
            choices = [2,8,10,16],
            default=10,
            required=True
        ),
        
        PropertyDef(
            name="decimalpointlocation",
            xml_type=XMLType.INTEGER, # à revoir plus tard vis à vis incompatibilité radix
            default=0,
            required=True
        ),
        
        PropertyDef(
            name="value",
            xml_type=XMLType.INTEGER,
            choices = ["VERTICAL","HORIZONTAL","VERTICAL|SHOWLABELS","HORIZONTAL|SHOWLABELS"],
            default="HORIZONTAL",
            required=True
        )
    ]
    
# =============================================================================
# Classe OkCombobox
# =============================================================================
class OkCombobox(BaseComponent):
    component_type = "OkCombobox"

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
            required=True
        ),

        PropertyDef(
            name="endpoint",
            xml_type=XMLType.STRING,
            default="0x00",
            required=True
        ),

        PropertyDef(
            name="bit",
            xml_type=XMLType.INTEGER,
            default=0,
            required=True
        ),
        
        PropertyDef(
            name="options",
            xml_type=XMLType.OPTIONS,
            default=[],
            required=True
        )
    ]