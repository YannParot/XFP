#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: options_handler.py
Description: Handle options of combobox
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
import xml.etree.ElementTree as ET

# =============================================================================
# Local import
# =============================================================================
from core.xml_types import XMLType
from core.xml_type_handler import XMLTypeHandler
from models.option_item import OptionItem

# =============================================================================
# Functions
# =============================================================================
def serialize_options(parent, prop, value):

    options_node = ET.SubElement(
        parent,
        prop.name
    )

    for option in value:

        item_node = ET.SubElement(
            options_node,
            "item"
        )

        item_node.set(
            "value",
            str(option.value)
        )

        item_node.text = option.text
        
        
def deserialize_options(parent, prop):

    options_node = parent.find(prop.name)

    if options_node is None:
        return []

    options = []

    for item_node in options_node.findall("item"):

        options.append(

            OptionItem(

                value=int(
                    item_node.get("value", 0)
                ),

                text=item_node.text or ""
            )
        )

    return options

# =============================================================================
# GLOBAL VARIABLES
# =============================================================================
HANDLER_TYPE = XMLType.OPTIONS

HANDLER = XMLTypeHandler(serializer=serialize_options,deserializer=deserialize_options)