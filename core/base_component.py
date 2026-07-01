#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: base_component.py
Description: Composant OPAL KELLY Front panel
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
from copy import deepcopy

# =============================================================================
# Local import
# =============================================================================
from core.xml_serializer import XMLSerializer

# =============================================================================
# CLASSE POUR REPRÉSENTER UN COMPOSANT XFP (Nouvelle version)
# =============================================================================
class BaseComponent:

    # -------------------------------------------------------------------------
    # Métadonnées de classe
    # -------------------------------------------------------------------------

    component_type = "object"

    schema = []

    # -------------------------------------------------------------------------
    # Construction
    # -------------------------------------------------------------------------

    def __init__(self, **kwargs):

        self.properties = {}
        self.children = []
        
        #initialisation du nom
        self.name = kwargs.pop("name", f"New {self.component_type}")

        # Valeurs par défaut du schema
        for prop in self.schema:

            self.properties[prop.name] = deepcopy(
                prop.default
            )

        # Valeurs fournies par l'utilisateur
        for key, value in kwargs.items():

            self[key] = value

    # -------------------------------------------------------------------------
    # Manipulation des élément enfants
    # -------------------------------------------------------------------------
    def add_child(self,component):

        self.children.append(component)

    def remove_child(self,component):
    
        self.children.remove(component)
        
    def clear_children(self):

        self.children.clear()
        
    def has_children(self):

        return len(self.children) > 0

    # -------------------------------------------------------------------------
    # PropertyDef helpers
    # -------------------------------------------------------------------------

    @classmethod
    def get_property_def(
        cls,
        property_name
    ):

        for prop in cls.schema:

            if prop.name == property_name:
                return prop

        return None

    @classmethod
    def has_property(
        cls,
        property_name
    ):

        return (
            cls.get_property_def(property_name)
            is not None
        )

    # -------------------------------------------------------------------------
    # API propriétés
    # -------------------------------------------------------------------------

    def get(
        self,
        property_name,
        default=None
    ):

        return self.properties.get(
            property_name,
            default
        )

    def set(
        self,
        property_name,
        value
    ):

        self[property_name] = value


    # -------------------------------------------------------------------------
    # Validation
    # -------------------------------------------------------------------------

    def validate(self):

        errors = []

        for prop in self.schema:

            value = self.properties.get(
                prop.name
            )

            if (
                prop.required
                and (
                    value is None
                    or value == ""
                    or value == []
                )
            ):
                errors.append(
                    f"{self.component_type}: "
                    f"'{prop.name}' est obligatoire"
                )

        return errors

    # -------------------------------------------------------------------------
    # XML
    # -------------------------------------------------------------------------

    def to_xml(self):
        
        element = XMLSerializer.serialize(self)
        
        for child in self.children:
            element.append(child.to_xml())
            
        return element

    @classmethod
    def from_xml(cls, element):

        return XMLSerializer.deserialize(cls, element)

    @property
    def xml_attributes(self):
        return{}

    def deserialize_xml_attributes(self, attributes):
        pass
    
    # -------------------------------------------------------------------------
    # Interface dictionnaire
    # -------------------------------------------------------------------------

    def __getitem__(
        self,
        key
    ):

        return self.properties[key]

    def __setitem__(
        self,
        key,
        value
    ):

        prop_def = self.get_property_def(key)

        # Validation future possible ici
        #
        # Exemple:
        #
        # if prop_def and prop_def.xml_type == XMLType.INTEGER:
        #     ...
        #

        self.properties[key] = value

    def __contains__(
        self,
        key
    ):

        return key in self.properties

    # -------------------------------------------------------------------------
    # Helpers graphiques
    # -------------------------------------------------------------------------

    @property
    def position(self):

        return self["position"]


    @position.setter
    def position(
        self,
        value
    ):

        self["position"] = value

    @property
    def size(self):

        return self["size"]
    

    @size.setter
    def size(
        self,
        value
    ):

        self["size"] = value

    @property
    def x(self):

        return self.position[0]

    @property
    def y(self):

        return self.position[1]

    @property
    def width(self):

        return self.size[0]

    @property
    def height(self):

        return self.size[1]

    # -------------------------------------------------------------------------
    # Représentation
    # -------------------------------------------------------------------------

    def __repr__(self):

        return (
            f"{self.__class__.__name__}"
            f"({self.properties})"
        )