#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: integer_handler.py
Description: Provide a handler to import or export integer in xfp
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

# =============================================================================
# Functions
# =============================================================================
def serialize_integer(parent, prop, value):

    node = ET.SubElement(
        parent,
        prop.name
    )

    node.text = str(int(value))


def deserialize_integer(parent, prop):

    node = parent.find(prop.name)

    if node is None:
        return None

    return int(node.text)

# =============================================================================
# GLOBAL VARIABLES
# =============================================================================
HANDLER_TYPE = XMLType.INTEGER

HANDLER = XMLTypeHandler(serializer=serialize_integer,deserializer=deserialize_integer)