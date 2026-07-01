#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: trigger_components.py
Description: XFP trigger components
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
from models.trigger_item import TriggerItem,TriggerType


# =============================================================================
# Classe OkTriggerButton
# =============================================================================
class OkTriggerButton(BaseComponent):
    component_type = "okTriggerButton"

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
            name="bit",
            xml_type=XMLType.INTEGER,
            default=0,
            required=True
        )
        ]

# =============================================================================
# Classe OkTriggerLog
# =============================================================================
class OkTriggerLog(BaseComponent):
    component_type = "okTriggerLog"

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
            name="trigger",
            xml_type=XMLType.TRIGGER,
            default=TriggerItem(),
            required=True
        )

        ]
    
    @property
    def trigger(self):
        return self["trigger"]
    
    def set_trigger(self,endpoint,bit=0,message="Trigger Message"):
        self["trigger"] = TriggerItem(trigger_type=TriggerType.BASE,
                                      endpoint=endpoint, 
                                      bit=bit, 
                                      message=message)
        
    

# =============================================================================
# Classe OkTriggerMessage
# =============================================================================
class OkTriggerMessage(BaseComponent):
    component_type = "okTriggerMessage"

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
            name="style",
            xml_type=XMLType.STRING,
            default="ALIGN_LEFT",
            required=True
        ),        
        
        PropertyDef(
            name="triggers",
            xml_type=XMLType.TRIGGER,
            default=[],
            required=True
        )

        ]
    
    @property
    def triggers(self):
        return self["triggers"]
    
    def add_trigger(self,endpoint,bit,message,delay = None,background = None,foreground = None):
        self["triggers"].append( TriggerItem(trigger_type =TriggerType.BASE,
                                    endpoint = endpoint,
                                    bit = bit,
                                    message = message,
                                    delay = delay,
                                    background = background,
                                    foreground = foreground
                                    ))
        
    def remove_trigger(self,index):
        del self["triggers"][index]
        
    def clear_triggers(self):
        self["triggers"].clear()    


# =============================================================================
# Classe OkTriggerSound
# =============================================================================
class OkTriggerSound(BaseComponent):
    component_type = "okTriggerSound"

    schema = [
        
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
            name="label",
            xml_type=XMLType.STRING,
            default="Label",
            required=True
        ),
        
        PropertyDef(
            name="soundfile",
            xml_type=XMLType.STRING,
            default="C:/",
            required=True
        )
        ]