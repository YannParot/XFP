#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: __init__.py
Description: register automatique pour la factory à l'import du module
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
from core.factory import ComponentFactory
from components.input_components import (
    OkPushbutton,
    OkToggleButton,
    OkToggleCheck,
    OkSlider,
    OkDigitEntry,
    OkCombobox
)

from components.display_components import(
    OkStaticText,
    OkStaticBox,
    OkLED,
    OkHex,
    OkGauge,
    OkDigitDisplay)

from components.key_components import OkKeyPanel

from components.trigger_components import(
    OkTriggerButton,
    OkTriggerLog,
    OkTriggerMessage,
    OkTriggerSound
    )

from .panel_component import OkPanel

# =============================================================================
# Register automatique pour la factory
# =============================================================================
ComponentFactory.register(OkPushbutton)
ComponentFactory.register(OkToggleButton)
ComponentFactory.register(OkToggleCheck)
ComponentFactory.register(OkSlider)
ComponentFactory.register(OkDigitEntry)
ComponentFactory.register(OkCombobox)

ComponentFactory.register(OkStaticText)
ComponentFactory.register(OkStaticBox)
ComponentFactory.register(OkLED)
ComponentFactory.register(OkHex)
ComponentFactory.register(OkGauge)
ComponentFactory.register(OkDigitDisplay)

ComponentFactory.register(OkKeyPanel)

ComponentFactory.register(OkTriggerButton)
ComponentFactory.register(OkTriggerLog)
ComponentFactory.register(OkTriggerMessage)
ComponentFactory.register(OkTriggerSound)

ComponentFactory.register(OkPanel)