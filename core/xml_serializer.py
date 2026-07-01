#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: xml_serializer.py
Description: Serialize or deserialize a component in XFP format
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
from xml_handlers import ALL_HANDLERS
from core.factory import ComponentFactory

# =============================================================================
# CLASSE POUR SERIALISER/DESERIALISER EN XML
# =============================================================================
class XMLSerializer:

    HANDLERS = {}

    for module in ALL_HANDLERS:

        HANDLERS[module.HANDLER_TYPE] = module.HANDLER

    @classmethod
    def serialize(cls, component):        

        attributes = {"class": component.component_type}   
        attributes.update(component.xml_attributes)

        root = ET.Element(
            "object",
            attributes
        )

        for prop in component.schema:

            value = component.get(prop.name)

            if value is None:
                continue

            handler = cls.HANDLERS.get(prop.xml_type)

            if handler is None:
                raise ValueError(
                    f"Aucun handler XML enregistré pour "
                    f"{prop.xml_type}"
                )

            handler.serializer(
                root,
                prop,
                value
            )

        return root

    @classmethod
    def deserialize(
        cls,
        component_cls,
        element
    ):

        kwargs = {}

        for prop in component_cls.schema:

            handler = cls.HANDLERS.get(prop.xml_type)

            if handler is None:
                raise ValueError(
                    f"Aucun handler XML enregistré pour "
                    f"{prop.xml_type}"
                )

            value = handler.deserializer(
                element,
                prop
            )

            if value is not None:
                kwargs[prop.name] = value

        component = component_cls(**kwargs)
        component.deserialize_xml_attributes(element.attrib)
        return component
    
    @classmethod
    def deserialize_tree(cls, element, warnings=None):

        if element.tag != "object":
            return None
    
        component_type = element.attrib.get("class")
    
        if component_type is None:
            raise ValueError("Attribut 'class' manquant")
    
        component_cls = ComponentFactory.get_class(component_type)
    
        if component_cls is None:
            if warnings is not None:
                warnings.append(f"Composant non enregistré : {component_type}")
            return None
    
        component = cls.deserialize(component_cls, element)
    
        for child_element in element:
    
            child = cls.deserialize_tree(child_element,warnings)
    
            if child is not None:
                component.add_child(child)
    
        return component