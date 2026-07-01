#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: factory.py
Description: Factory pour les composants compatible de l'ancienne classe 
             ComposantXFP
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
from core.XFP_component import XFPComponent

class ComponentFactory:
    _registry = {}

    @classmethod
    def register(cls, component_cls):
        cls._registry[component_cls.component_type] = component_cls

    @classmethod
    def create(cls, component_type, **kwargs):
        component_cls = cls._registry.get(component_type)

        if component_cls is None:
            return XFPComponent(component_type, **kwargs) #retrocompatibilité

        return component_cls(**kwargs)
    
    @classmethod
    def get_class(cls, component_type):
        return cls._registry.get(component_type)