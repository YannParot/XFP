#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: tuple2i_handler.py
Description: Provide a handler to import or export boolean in xfp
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
def serialize_tuple2i(parent, prop, value):

    node = ET.SubElement(
        parent,
        prop.name
    )

    node.text = f"{value[0]},{value[1]}"


def deserialize_tuple2i(parent, prop):

    node = parent.find(prop.name)

    if node is None:
        return None

    try:

        x, y = node.text.split(",")

        return (
            int(x.strip()),
            int(y.strip())
        )

    except Exception:

        raise ValueError(
            f"Valeur tuple2i invalide pour "
            f"'{prop.name}': {node.text}"
        )

# =============================================================================
# GLOBAL VARIABLES
# =============================================================================
HANDLER_TYPE = XMLType.TUPLE2I

HANDLER = XMLTypeHandler(serializer=serialize_tuple2i,deserializer=deserialize_tuple2i)