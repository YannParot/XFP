#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: pipe_components.py
Description: XFP pipe components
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
class OkFilePipe(BaseComponent):
    component_type = "okFilePipe"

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
            default="0x20",
            required=True
        ),
        
        PropertyDef(
            name="filename",
            xml_type=XMLType.STRING,
            default="filename",
            required=True
        ),
        
        PropertyDef(
            name="length",
            xml_type=XMLType.INTEGER,
            default=0,
            required=True
        ),
        
        PropertyDef(
            name="blocksize",
            xml_type=XMLType.INTEGER,
            default=None,
            required=False
        ),
        
        PropertyDef(
            name="chunksize",
            xml_type=XMLType.INTEGER,
            default=None,
            required=False
        ),
        
        PropertyDef(
            name="append",
        ),
        
        PropertyDef(
            name="starttrigger",
            xml_type=XMLType.STRING,
            default=None,
            required=False
        ),
        
        PropertyDef(
            name="stoptrigger",
            xml_type=XMLType.STRING,
            default=None,
            required=False
        )

        ]