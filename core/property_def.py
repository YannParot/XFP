#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: property_def.py
Description: Structure de donnée représentant les propriétés d'un composant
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
from typing import Any
from dataclasses import dataclass

# =============================================================================
# Local import
# =============================================================================
from core.xml_types import XMLType

# =============================================================================
# Classe définissant les méthodes en fonctions des types
# =============================================================================

@dataclass
class PropertyDef:

    # Nom de la propriété dans le composant
    name: str

    # Type XML utilisé pour la sérialisation
    xml_type: XMLType = XMLType.STRING

    # Valeur par défaut
    default: Any = None

    # Propriété obligatoire
    required: bool = False

    # Métadonnées UI
    editor: str = "text"

    # Pour les combobox
    choices: list | None = None

    # Attributs XML éventuels
    #
    # Exemple:
    # <label align="bottom">X</label>
    #
    # donnerait :
    # xml_attributes={"align": "bottom"}
    #
    xml_attributes: dict | None = None

    def __post_init__(self):

        if self.xml_attributes is None:
            self.xml_attributes = {}