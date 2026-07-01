#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: XFP_component.py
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
from typing import Dict, List
import xml.etree.ElementTree as ET

class XFPComponent:
    """Classe pour représenter un composant XFP avec toutes ses propriétés."""
    
    # Types de composants supportés et leurs propriétés requises (variable de classe)
    COMPONENT_TYPES: Dict[str, Dict] = {
        # Wire In
        "okPushbutton": {
            "type": "Wire In",
            "required": ["label", "position", "size", "endpoint", "bit"],
            "optional": ["tooltip"],
            "defaults": {"label": "Button", "position": (10, 10), "size": (60, 30), "endpoint": "0x00", "bit": 0, "tooltip": ""}
        },
        "okCombobox": {
            "type": "Wire In",
            "required": ["position", "size", "endpoint", "bit", "options"],
            "optional": ["label", "tooltip"],
            "defaults": {
                "position": (10, 10), 
                "size": (100, -1), 
                "endpoint": "0x00", 
                "bit": 0, 
                "options": [{"value": "0", "text": "Item1"}, {"value": "1", "text": "Item2"}],
                "label": "",
                "tooltip": ""
            }
        },
        "okSlider": {
            "type": "Wire In",
            "required": ["position", "size", "endpoint", "bit"],
            "optional": ["label", "tooltip", "style", "minvalue", "maxvalue", "value"],
            "defaults": {
                "position": (10, 10), 
                "size": (25, 100), 
                "endpoint": "0x00", 
                "bit": 0,
                "minvalue": 0,
                "maxvalue": 255,
                "value": 0,
                "style": "",
                "label": "",
                "tooltip": ""
            }
        },
        "okDigitEntry": {
            "type": "Wire In",
            "required": ["position", "size", "endpoint", "bit", "radix"],
            "optional": ["label", "tooltip", "minvalue", "maxvalue", "value"],
            "defaults": {
                "position": (10, 10), 
                "size": (200, 30), 
                "endpoint": "0x00", 
                "bit": 0, 
                "radix": 16,
                "minvalue": 0,
                "maxvalue": 16777215,
                "value": 0,
                "label": "",
                "tooltip": ""
            }
        },
        "okToggleButton": {
            "type": "Wire In",
            "required": ["label", "position", "endpoint", "bit"],
            "optional": ["size", "tooltip"],
            "defaults": {"label": "Toggle", "position": (10, 10), "size": (20, 20), "endpoint": "0x00", "bit": 0, "tooltip": ""}
        },
        "okToggleCheck": {
            "type": "Wire In",
            "required": ["label", "position", "endpoint", "bit"],
            "optional": ["size", "tooltip"],
            "defaults": {"label": "Check", "position": (10, 10), "size": (100, 20), "endpoint": "0x00", "bit": 0, "tooltip": ""}
        },
        "okKeyPanel": {
            "type": "Wire In, Trigger In",
            "required": ["position", "size", "endpoint"],
            "optional": ["label", "tooltip", "color", "keys"],
            "defaults": {
                "position": (10, 10), 
                "size": (100, 55), 
                "endpoint": "0x00", 
                "label": "",
                "color": "#b0f0b0",
                "tooltip": "",
                "keys": []
            }
        },
        
        # Wire Out
        "okLED": {
            "type": "Wire Out",
            "required": ["position", "size", "endpoint", "bit", "color", "style"],
            "optional": ["label", "tooltip"],
            "defaults": {
                "position": (10, 10), 
                "size": (20, 20), 
                "endpoint": "0x20", 
                "bit": 0, 
                "color": "#00ff00", 
                "style": "SQUARE",
                "label": {"text": "", "align": "bottom"},
                "tooltip": ""
            }
        },
        "okDigitDisplay": {
            "type": "Wire Out",
            "required": ["position", "size", "endpoint", "bit", "radix"],
            "optional": ["label", "tooltip", "maxvalue"],
            "defaults": {
                "position": (10, 10), 
                "size": (200, 30), 
                "endpoint": "0x20", 
                "bit": 0, 
                "radix": 16,
                "maxvalue": 65535,
                "label": "",
                "tooltip": ""
            }
        },
        "okHex": {
            "type": "Wire Out",
            "required": ["position", "size", "endpoint", "bit"],
            "optional": ["label", "tooltip"],
            "defaults": {
                "position": (10, 10), 
                "size": (35, 50), 
                "endpoint": "0x20", 
                "bit": 0,
                "label": "",
                "tooltip": ""
            }
        },
        "okGauge": {
            "type": "Wire Out",
            "required": ["position", "size", "endpoint", "bit"],
            "optional": ["label", "tooltip", "style", "range"],
            "defaults": {
                "position": (10, 10), 
                "size": (150, 15), 
                "endpoint": "0x20", 
                "bit": 0,
                "style": "HORIZONTAL",
                "range": 65535,
                "label": "",
                "tooltip": ""
            }
        },
        
        # Trigger
        "okTriggerButton": {
            "type": "Trigger In",
            "required": ["label", "position", "size", "endpoint", "bit"],
            "optional": ["tooltip"],
            "defaults": {"label": "Trigger", "position": (10, 10), "size": (60, 20), "endpoint": "0x40", "bit": 0, "tooltip": ""}
        },
        "okTriggerLog": {
            "type": "Trigger Out",
            "required": ["position", "size"],
            "optional": ["label", "tooltip", "triggers"],
            "defaults": {
                "position": (10, 10), 
                "size": (350, 100),
                "label": "",
                "tooltip": "",
                "triggers": []
            }
        },
        "okTriggerMessage": {
            "type": "Trigger Out",
            "required": ["position", "size"],
            "optional": ["label", "tooltip", "style", "triggers"],
            "defaults": {
                "position": (10, 10), 
                "size": (200, 20),
                "style": "",
                "label": "",
                "tooltip": "",
                "triggers": []
            }
        },
        "okTriggerSound": {
            "type": "Trigger Out",
            "required": ["endpoint", "bit"],
            "optional": ["label", "tooltip", "soundfile", "position", "size"],
            "defaults": {
                "position": (10, 10), 
                "size": (200, 100),
                "endpoint": "0x40", 
                "bit": 0,
                "soundfile": "",
                "label": "",
                "tooltip": ""
            }
        },
        
        # Décoratifs
        "okStaticText": {
            "type": "Decorative",
            "required": ["label", "position", "size"],
            "optional": ["tooltip"],
            "defaults": {"label": "Text", "position": (10, 10), "size": (60, 20), "tooltip": ""}
        },
        "okStaticBox": {
            "type": "Decorative",
            "required": ["label", "position", "size"],
            "optional": ["tooltip"],
            "defaults": {"label": "Group", "position": (10, 10), "size": (150, 100), "tooltip": ""}
        },
        
        # Avancés
        "okPLL22150": {
            "type": "Advanced",
            "required": [],
            "optional": ["label", "position", "size", "p", "q", "divider1", "divider2", "output0", "output1", "output2", "output3", "output4", "output5", "tooltip"],
            "defaults": {
                "position": (10, 10), 
                "size": (100, 15),
                "p": 400,
                "q": 48,
                "divider1": {"source": "vco", "value": 8},
                "divider2": {"source": "ref", "value": 4},
                "output0": {"source": "div1byn", "value": "on"},
                "output1": {"source": "off", "value": "off"},
                "output2": {"source": "off", "value": "off"},
                "output3": {"source": "off", "value": "off"},
                "output4": {"source": "off", "value": "off"},
                "output5": {"source": "off", "value": "off"},
                "label": "",
                "tooltip": ""
            }
        },
        "okPLL22393": {
            "type": "Advanced",
            "required": [],
            "optional": ["label", "position", "size", "pll0", "pll1", "output0", "output1", "output2", "output3", "tooltip"],
            "defaults": {
                "position": (10, 10), 
                "size": (100, 15),
                "pll0": {"p": 400, "q": 48},
                "pll1": {"p": 397, "q": 43},
                "output0": {"source": "pll0_0", "divider": 8, "value": "on"},
                "output1": {"source": "pll1_180", "divider": 16, "value": "on"},
                "output2": {"source": "off", "divider": 1, "value": "off"},
                "output3": {"source": "off", "divider": 1, "value": "off"},
                "label": "",
                "tooltip": ""
            }
        },
        "okFilePipe": {
            "type": "Advanced",
            "required": ["position", "size", "endpoint"],
            "optional": ["label", "tooltip", "direction", "length", "append", "filename", "starttrigger", "donetrigger"],
            "defaults": {
                "position": (10, 10), 
                "size": (60, 20),
                "endpoint": "0xa0",
                "direction": "Pipe In",
                "length": 1024,
                "append": False,
                "filename": "",
                "starttrigger": {"endpoint": "0x00", "bit": 0},
                "donetrigger": {"endpoint": "0x00", "bit": 0},
                "label": "",
                "tooltip": ""
            }
        },
    }
    
    # Styles possibles pour les LEDs
    LED_STYLES: List[str] = ["SQUARE", "ROUND"]
    
    # Alignements possibles pour les labels des LEDs
    LED_ALIGN_OPTIONS: List[str] = ["left", "right", "top", "bottom"]
    
    # Radix : Mapping entre noms affichés et valeurs numériques
    RADIX_DISPLAY_NAMES: Dict[int, str] = {
        16: "HEX",
        10: "DEC",
        2: "BIN",
        8: "OCT"
    }
    RADIX_VALUES: List[int] = [16, 10, 2, 8]
    
    # Directions pour okFilePipe
    PIPE_DIRECTIONS: List[str] = ["Pipe In", "Pipe Out", "Trigger In"]
    
    # Styles pour okSlider et okGauge
    SLIDER_STYLES: List[str] = ["", "VERTICAL", "HORIZONTAL", "SHOWLABELS", "VERTICAL|SHOWLABELS", "HORIZONTAL|SHOWLABELS"]
    GAUGE_STYLES: List[str] = ["", "HORIZONTAL", "VERTICAL", "RAISED_BORDER", "ALIGN_CENTER"]
    
    # Sources pour les dividers et outputs des PLL
    PLL_SOURCES: List[str] = ["ref", "vco"]
    OUTPUT_SOURCES_PLL22150: List[str] = [
        "ref", "div1byn", "div1by2", "div1by3", 
        "div2byn", "div2by2", "div2by4", "off"
    ]
    OUTPUT_SOURCES_PLL22393: List[str] = [
        "pll0_0", "pll0_90", "pll0_180", "pll0_270",
        "pll1_0", "pll1_90", "pll1_180", "pll1_270", "off"
    ]
    
    # Couleurs prédéfinies pour les composants
    COMPONENT_COLORS = {
        "okPushbutton": "lightgray",
        "okToggleButton": "white",
        "okToggleCheck": "white",
        "okLED": "#00ff00",
        "okDigitDisplay": "white",
        "okHex": "white",
        "okSlider": "lightgray",
        "okGauge": "lightblue",
        "okTriggerButton": "lightyellow",
        "okTriggerLog": "lightgray",
        "okTriggerMessage": "lightgray",
        "okTriggerSound": "lightgray",
        "okPLL22150": "lightcyan",
        "okPLL22393": "lightcyan",
        "okFilePipe": "#FF69B4",
        "okKeyPanel": "#b0f0b0",
        "okCombobox": "white",
        "okDigitEntry": "white",
        "okStaticText": "white",
        "okStaticBox": "white"
    }
    
    def __init__(self, component_type: str, **kwargs):
        """
        Initialise un composant XFP.
        
        Args:
            component_type: Type du composant (ex: "okPushbutton").
            **kwargs: Propriétés du composant (ex: label="Bouton 1", position=(10, 10), etc.).
        """
        if component_type not in self.COMPONENT_TYPES:
            raise ValueError(f"Type de composant inconnu: {component_type}")
        
        self.component_type = component_type
        self.properties = kwargs
        
        # Appliquer les valeurs par défaut pour les propriétés manquantes
        defaults = self.COMPONENT_TYPES[component_type].get("defaults", {})
        for key, value in defaults.items():
            if key not in self.properties:
                self.properties[key] = value
        
        # Extraire x et y depuis position
        if "position" in self.properties:
            pos = self.properties["position"]
            if isinstance(pos, (list, tuple)) and len(pos) >= 2:
                self.x, self.y = pos[0], pos[1]
        
        # Extraire width et height depuis size
        if "size" in self.properties:
            size = self.properties["size"]
            if isinstance(size, (list, tuple)) and len(size) >= 2:
                self.width, self.height = size[0], size[1]
    
    def to_xml(self) -> ET.Element:
        """Convertit le composant en élément XML."""
        element = ET.Element("object", {"class": self.component_type})
        
        for key, value in self.properties.items():
            if key == "options" and self.component_type == "okCombobox":
                options_element = ET.SubElement(element, "options")
                for item in value:
                    item_element = ET.SubElement(options_element, "item", {"value": item["value"]})
                    item_element.text = item["text"]
            elif key == "label" and self.component_type == "okLED" and isinstance(value, dict):
                label_text = value.get("text", "")
                label_align = value.get("align", "bottom")
                label_element = ET.SubElement(element, "label", {"align": label_align})
                label_element.text = label_text
            elif key == "triggers" and self.component_type == "okTriggerLog":
                for trigger in value:
                    trigger_element = ET.SubElement(element, "trigger")
                    ET.SubElement(trigger_element, "endpoint").text = trigger.get("endpoint", "0x00")
                    ET.SubElement(trigger_element, "bit").text = str(trigger.get("bit", 0))
                    if "message" in trigger:
                        ET.SubElement(trigger_element, "message").text = trigger["message"]
            elif key == "triggers" and self.component_type == "okTriggerMessage":
                for trigger in value:
                    trigger_element = ET.SubElement(element, "trigger")
                    ET.SubElement(trigger_element, "endpoint").text = trigger.get("endpoint", "0x00")
                    ET.SubElement(trigger_element, "bit").text = str(trigger.get("bit", 0))
                    if "message" in trigger:
                        ET.SubElement(trigger_element, "message").text = trigger["message"]
                    if "delay" in trigger:
                        ET.SubElement(trigger_element, "delay").text = str(trigger["delay"])
                    if "background" in trigger:
                        ET.SubElement(trigger_element, "background").text = trigger["background"]
                    if "foreground" in trigger:
                        ET.SubElement(trigger_element, "foreground").text = trigger["foreground"]
            elif key == "keys" and self.component_type == "okKeyPanel":
                keys_element = ET.SubElement(element, "keys")
                for key_item in value:
                    key_type = key_item.get("type", "KeyButton")
                    key_element = ET.SubElement(keys_element, key_type, {"keycode": key_item.get("keycode", "")})
                    ET.SubElement(key_element, "endpoint").text = key_item.get("endpoint", "0x00")
                    ET.SubElement(key_element, "bit").text = str(key_item.get("bit", 0))
                    if key_item.get("up", False):
                        ET.SubElement(key_element, "up")
            elif key == "starttrigger" and isinstance(value, dict):
                trigger_element = ET.SubElement(element, "starttrigger")
                ET.SubElement(trigger_element, "endpoint").text = value.get("endpoint", "0x00")
                ET.SubElement(trigger_element, "bit").text = str(value.get("bit", 0))
            elif key == "donetrigger" and isinstance(value, dict):
                trigger_element = ET.SubElement(element, "donetrigger")
                ET.SubElement(trigger_element, "endpoint").text = value.get("endpoint", "0x00")
                ET.SubElement(trigger_element, "bit").text = str(value.get("bit", 0))
            elif key == "append" and value:
                ET.SubElement(element, "append")
            elif key in ["divider1", "divider2"] and isinstance(value, dict) and self.component_type == "okPLL22150":
                divider_element = ET.SubElement(element, key, {"source": value.get("source", "vco")})
                divider_element.text = str(value.get("value", 8))
            elif key.startswith("output") and isinstance(value, dict) and self.component_type == "okPLL22150":
                output_element = ET.SubElement(element, key, {"source": value.get("source", "off")})
                output_element.text = value.get("value", "off")
            elif key.startswith("pll") and isinstance(value, dict) and self.component_type == "okPLL22393":
                pll_element = ET.SubElement(element, key, {"p": value.get("p", 0), "q": value.get("q", 0)})
            elif key.startswith("output") and isinstance(value, dict) and self.component_type == "okPLL22393":
                output_element = ET.SubElement(element, key, {
                    "source": value.get("source", "off"),
                    "divider": value.get("divider", 1)
                })
                output_element.text = value.get("value", "off")
            elif key in ["p", "q"] and self.component_type in ["okPLL22150", "okPLL22393"]:
                sub_element = ET.SubElement(element, key)
                sub_element.text = str(value)
            elif isinstance(value, (list, tuple)) and key not in ["options", "size", "position"]:
                value = ",".join(map(str, value))
                sub_element = ET.SubElement(element, key)
                sub_element.text = str(value)
            elif key in ["size", "position"]:
                sub_element = ET.SubElement(element, key)
                sub_element.text = str(value[0])+","+str(value[1])
            else:
                sub_element = ET.SubElement(element, key)
                sub_element.text = str(value)
        
        return element
    
    @classmethod
    def from_xml(cls, xml_element: ET.Element) -> 'XFPComponent':
        """Crée un composant XFP à partir d'un élément XML."""
        component_type = xml_element.get("class")
        if component_type not in cls.COMPONENT_TYPES:
            raise ValueError(f"Type de composant inconnu dans le XML: {component_type}")
        
        properties = {}
        for child in xml_element:
            if child.tag == "options":
                options = []
                for item in child.findall("item"):
                    options.append({"value": item.get("value"), "text": item.text})
                properties["options"] = options
            elif child.tag == "label" and component_type == "okLED":
                properties["label"] = {
                    "text": child.text if child.text else "",
                    "align": child.get("align", "bottom")
                }
            elif child.tag == "label":
                properties["label"] = child.text if child.text else ""
            elif child.tag == "triggers" and component_type == "okTriggerLog":
                triggers = []
                for trigger in child.findall("trigger"):
                    trigger_data = {
                        "endpoint": trigger.find("endpoint").text if trigger.find("endpoint") is not None else "0x00",
                        "bit": int(trigger.find("bit").text) if trigger.find("bit") is not None else 0,
                        "message": trigger.find("message").text if trigger.find("message") is not None else ""
                    }
                    triggers.append(trigger_data)
                properties["triggers"] = triggers
            elif child.tag == "triggers" and component_type == "okTriggerMessage":
                triggers = []
                for trigger in child.findall("trigger"):
                    trigger_data = {
                        "endpoint": trigger.find("endpoint").text if trigger.find("endpoint") is not None else "0x00",
                        "bit": int(trigger.find("bit").text) if trigger.find("bit") is not None else 0,
                        "message": trigger.find("message").text if trigger.find("message") is not None else "",
                        "delay": float(trigger.find("delay").text) if trigger.find("delay") is not None else 0.0,
                        "background": trigger.find("background").text if trigger.find("background") is not None else "",
                        "foreground": trigger.find("foreground").text if trigger.find("foreground") is not None else ""
                    }
                    triggers.append(trigger_data)
                properties["triggers"] = triggers
            elif child.tag == "keys" and component_type == "okKeyPanel":
                keys = []
                for key in child.findall("*"):
                    key_data = {
                        "type": key.tag,
                        "keycode": key.get("keycode", ""),
                        "endpoint": key.find("endpoint").text if key.find("endpoint") is not None else "0x00",
                        "bit": int(key.find("bit").text) if key.find("bit") is not None else 0,
                        "up": key.find("up") is not None
                    }
                    keys.append(key_data)
                properties["keys"] = keys
            elif child.tag == "starttrigger":
                properties["starttrigger"] = {
                    "endpoint": child.find("endpoint").text if child.find("endpoint") is not None else "0x00",
                    "bit": int(child.find("bit").text) if child.find("bit") is not None else 0
                }
            elif child.tag == "donetrigger":
                properties["donetrigger"] = {
                    "endpoint": child.find("endpoint").text if child.find("endpoint") is not None else "0x00",
                    "bit": int(child.find("bit").text) if child.find("bit") is not None else 0
                }
            elif child.tag == "append":
                properties["append"] = True
            elif child.tag in ["divider1", "divider2"] and component_type == "okPLL22150":
                properties[child.tag] = {
                    "source": child.get("source", "vco"),
                    "value": int(child.text) if child.text else 8
                }
            elif child.tag.startswith("output") and component_type == "okPLL22150":
                properties[child.tag] = {
                    "source": child.get("source", "off"),
                    "value": child.text if child.text else "off"
                }
            elif child.tag.startswith("pll") and component_type == "okPLL22393":
                properties[child.tag] = {
                    "p": int(child.get("p", 0)),
                    "q": int(child.get("q", 0))
                }
            elif child.tag.startswith("output") and component_type == "okPLL22393":
                properties[child.tag] = {
                    "source": child.get("source", "off"),
                    "divider": int(child.get("divider", 1)),
                    "value": child.text if child.text else "off"
                }
            elif child.tag in ["p", "q"] and component_type in ["okPLL22150", "okPLL22393"]:
                properties[child.tag] = int(child.text) if child.text else 0
            elif child.tag in ["position", "size"]:
                parts = child.text.split(",") if child.text else ["0", "0"]
                if len(parts) == 2:
                    try:
                        properties[child.tag] = (int(parts[0]), int(parts[1]))
                    except ValueError:
                        properties[child.tag] = (0, 0)
                else:
                    properties[child.tag] = (0, 0)
            else:
                if child.tag == "radix":
                    try:
                        properties[child.tag] = int(child.text)
                    except ValueError:
                        properties[child.tag] = 16
                else:
                    properties[child.tag] = child.text
        
        return cls(component_type, **properties)