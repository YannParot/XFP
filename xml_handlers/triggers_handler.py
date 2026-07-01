#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: triggers_handler.py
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
from models.trigger_item import TriggerType, TriggerItem

# =============================================================================
# Functions
# =============================================================================
def serialize_triggers(parent, prop, value):

    triggers_node = ET.SubElement(
        parent,
        prop.name
    )

    for trigger in value:

        item_node = ET.SubElement(
            triggers_node,
            str(trigger.trigger_type.value)
        )
        
        endpoint_node = ET.SubElement(
            item_node,
            "endpoint"
        )
        
        endpoint_node.text = str(trigger.endpoint)
        
        bit_node = ET.SubElement(
            item_node,
            "bit"
        )
        
        bit_node.text = str(int(trigger.bit))

        if trigger.delay is not None:
            delay_node = ET.SubElement(
                item_node,
                "delay"
            )
            delay_node.text = str(float(trigger.delay))
        
        if trigger.message is not None:
            message_node = ET.SubElement(
                item_node,
                "message"
            )
            message_node.text = str(trigger.message)
            
        if trigger.background is not None:
            background_node = ET.SubElement(
                item_node,
                "background"
            )
            background_node.text = str(trigger.background)
            
        if trigger.foreground is not None:
            foreground_node = ET.SubElement(
                item_node,
                "foreground"
            )
            foreground_node.text = str(trigger.foreground)
        
        
def deserialize_triggers(parent, prop):

    triggers_node = parent.find(prop.name)

    if triggers_node is None:
        return []

    triggers = []

    for item_node in triggers_node:

        trigger_type = TriggerType(item_node.tag)
        
        endpoint_node = item_node.find("endpoint")
        bit_node = item_node.find("bit")
        delay_node = item_node.find("delay")
        message_node = item_node.find("message")
        background_node = item_node.find("background")
        foreground_node = item_node.find("foreground")
        

        trigger = TriggerItem(
            trigger_type=trigger_type,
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
            delay = (
                float(delay_node.text)
                if delay_node is not None
                else None
                ),
            message = (
                message_node.text
                if message_node is not None
                else None
                ),
            background = (
                background_node.text
                if background_node is not None
                else None
                ),
            foreground = (
                foreground_node.text
                if foreground_node is not None
                else None
                ),
            
            
        )

        triggers.append(trigger)
    
    return triggers

# =============================================================================
# GLOBAL VARIABLES
# =============================================================================
HANDLER_TYPE = XMLType.TRIGGER

HANDLER = XMLTypeHandler(serializer=serialize_triggers,deserializer=deserialize_triggers)