#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: keys_handler.py
Description: 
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
from models.key_item import KeyItem,KeyEventType

# =============================================================================
# Functions
# =============================================================================
def serialize_keys(parent, prop, value):

    keys_node = ET.SubElement(
        parent,
        prop.name
    )

    for key in value:

        item_node = ET.SubElement(
            keys_node,
            str(key.event_type.value)
        )

        item_node.set(
            "keycode",
            str(key.keycode)
        )
        
        if bool(key.uptag) and key.event_type == KeyEventType.TRIGGER:
            ET.SubElement(
                item_node,
                "up"
            )
        
        endpoint_node = ET.SubElement(
            item_node,
            "endpoint"
        )
        
        endpoint_node.text = str(key.endpoint)
        
        bit_node = ET.SubElement(
            item_node,
            "bit"
        )
        
        bit_node.text = str(int(key.bit))

        
        
        
def deserialize_keys(parent, prop):

    keys_node = parent.find(prop.name)

    if keys_node is None:
        return []

    keys = []

    for item_node in keys_node:

        event_type = KeyEventType(item_node.tag)
        
        endpoint_node = item_node.find("endpoint")
        bit_node = item_node.find("bit")

        key = KeyItem(
            event_type=event_type,
            keycode=item_node.get("keycode", ""),
            endpoint=(
                endpoint_node.text
                if endpoint_node is not None
                else ""
            ),
            bit=(
                int(bit_node.text)
                if bit_node is not None
                else 0
            ),
            uptag=(
                item_node.find("up") is not None
            )
        )

        keys.append(key)
    
    return keys

# =============================================================================
# GLOBAL VARIABLES
# =============================================================================
HANDLER_TYPE = XMLType.KEYS

HANDLER = XMLTypeHandler(serializer=serialize_keys,deserializer=deserialize_keys)