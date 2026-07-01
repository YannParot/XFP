#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: Opal Kelly XFP Builder.py
Description: A graphical interface for creating, editing, and exporting 
XFP (XML FrontPanel) files for Opal Kelly.
This program allows you to visually design an interface with all supported
component types (buttons, LEDs, displays, etc.), position them using
drag-and-drop, and export/import .xfp files.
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

#----------------standard import------------------#

#---------------third party import----------------#

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import xml.etree.ElementTree as ET
import re
from typing import Dict, List, Optional, Tuple, Any
from copy import deepcopy


#------------------local import-------------------#
from core.XFP_component import XFPComponent
import components #enregistrement auto dans la factory
from core.factory import ComponentFactory

#-------------------Constants---------------------#

#--------------------Functions--------------------#
# =============================================================================
# UTILITAIRES DE VALIDATION
# =============================================================================

def is_valid_hex(value: str) -> bool:
    """Vérifie si une chaîne est un nombre hexadécimal valide (ex: 0x20)."""
    return re.match(r'^0x[0-9a-fA-F]+$', value) is not None


def is_valid_color(value: str) -> bool:
    """Vérifie si une chaîne est une couleur valide au format #RRGGBB."""
    return re.match(r'^#[0-9a-fA-F]{6}$', value) is not None


def is_valid_bit(value: str) -> bool:
    """Vérifie si une chaîne est un bit valide (entier entre 0 et 15)."""
    try:
        bit = int(value)
        return 0 <= bit <= 15
    except ValueError:
        return False


def is_valid_number(value: str, min_val: int = None, max_val: int = None) -> bool:
    """Vérifie si une chaîne est un nombre entier valide, optionnellement dans un intervalle."""
    try:
        num = int(value)
        if min_val is not None and num < min_val:
            return False
        if max_val is not None and num > max_val:
            return False
        return True
    except ValueError:
        return False

#---------------------Classes---------------------#


# =============================================================================
# CLASSE POUR GÉRER L'HISTORIQUE (ANNULER/RÉTABLIR)
# =============================================================================

class HistoryManager:
    """Gère l'historique des actions pour permettre Annuler/Rétablir."""
    
    def __init__(self):
        self.undo_stack: List[Dict] = []
        self.redo_stack: List[Dict] = []
    
    def push(self, action: Dict):
        """Ajoute une action à la pile d'annulation."""
        self.undo_stack.append(action)
        self.redo_stack.clear()
    
    def undo(self) -> Optional[Dict]:
        """Annule la dernière action et la place dans la pile de rétablissement."""
        if not self.undo_stack:
            return None
        action = self.undo_stack.pop()
        self.redo_stack.append(action)
        return action
    
    def redo(self) -> Optional[Dict]:
        """Rétablit la dernière action annulée."""
        if not self.redo_stack:
            return None
        action = self.redo_stack.pop()
        self.undo_stack.append(action)
        return action


# =============================================================================
# CLASSE POUR GÉRER LES PANELS ET L'EXPORT/IMPORT XML
# =============================================================================

class XFPBuilder:
    """Classe pour gérer la création, l'export et l'import des fichiers XFP."""
    
    def __init__(self):
        self.panels: Dict[str, Dict] = {}
        self.current_panel: Optional[str] = None
        self.history = HistoryManager()
    
    def add_panel(self, name: str, title: str = "", size: Tuple[int, int] = (400, 300)):
        if name in self.panels:
            raise ValueError(f"Un panel avec le nom '{name}' existe déjà.")
        self.panels[name] = {"title": title, "size": size, "components": []}
        self.current_panel = name
        self.history.push({"action": "add_panel", "name": name, "title": title, "size": size})
    
    def delete_panel(self, name: str):
        if name not in self.panels:
            raise ValueError(f"Panel '{name}' introuvable.")
        panel_data = self.panels[name]
        self.history.push({"action": "delete_panel", "name": name, "data": deepcopy(panel_data)})
        del self.panels[name]
        if self.current_panel == name:
            self.current_panel = None
    
    def rename_panel(self, old_name: str, new_name: str):
        if old_name not in self.panels:
            raise ValueError(f"Panel '{old_name}' introuvable.")
        if new_name in self.panels:
            raise ValueError(f"Un panel avec le nom '{new_name}' existe déjà.")
        panel_data = self.panels[old_name]
        del self.panels[old_name]
        self.panels[new_name] = panel_data
        if self.current_panel == old_name:
            self.current_panel = new_name
    
    def reorder_panels(self, new_order: List[str]):
        if len(new_order) != len(set(new_order)):
            raise ValueError("Les noms de panels doivent être uniques.")
        if set(new_order) != set(self.panels.keys()):
            raise ValueError("La liste des panels ne correspond pas aux panels existants.")
        old_panels = self.panels.copy()
        self.panels.clear()
        for name in new_order:
            self.panels[name] = old_panels[name]
        if self.current_panel and self.current_panel not in self.panels:
            self.current_panel = new_order[0] if new_order else None
    
    def add_component(self, component: XFPComponent, panel_name: Optional[str] = None):
        if panel_name is None:
            panel_name = self.current_panel
        if panel_name not in self.panels:
            if self.panels:
                panel_name = list(self.panels.keys())[0]
                self.current_panel = panel_name
            else:
                raise ValueError("Aucun panel disponible.")
        self.history.push({"action": "add_component", "panel_name": panel_name, "component": deepcopy(component)})
        self.panels[panel_name]["components"].append(component)
    
    def delete_component(self, index: int, panel_name: Optional[str] = None):
        if panel_name is None:
            panel_name = self.current_panel
        if panel_name not in self.panels:
            raise ValueError(f"Panel '{panel_name}' introuvable.")
        if index < 0 or index >= len(self.panels[panel_name]["components"]):
            raise ValueError("Index de composant invalide.")
        component = self.panels[panel_name]["components"][index]
        self.history.push({"action": "delete_component", "panel_name": panel_name, "index": index, "component": deepcopy(component)})
        del self.panels[panel_name]["components"][index]
    
    def update_component(self, index: int, new_component: XFPComponent, panel_name: Optional[str] = None):
        if panel_name is None:
            panel_name = self.current_panel
        if panel_name not in self.panels:
            raise ValueError(f"Panel '{panel_name}' introuvable.")
        if index < 0 or index >= len(self.panels[panel_name]["components"]):
            raise ValueError("Index de composant invalide.")
        old_component = self.panels[panel_name]["components"][index]
        self.history.push({
            "action": "update_component",
            "panel_name": panel_name,
            "index": index,
            "old_component": deepcopy(old_component),
            "new_component": deepcopy(new_component)
        })
        self.panels[panel_name]["components"][index] = new_component
    
    def undo(self):
        action = self.history.undo()
        if action is None:
            return False
        if action["action"] == "add_panel":
            del self.panels[action["name"]]
            if self.current_panel == action["name"]:
                self.current_panel = None
        elif action["action"] == "delete_panel":
            self.panels[action["name"]] = action["data"]
            self.current_panel = action["name"]
        elif action["action"] == "add_component":
            panel_name = action["panel_name"]
            if panel_name in self.panels:
                components = self.panels[panel_name]["components"]
                if components and components[-1].component_type == action["component"].component_type:
                    components.pop()
        elif action["action"] == "delete_component":
            panel_name = action["panel_name"]
            if panel_name in self.panels:
                self.panels[panel_name]["components"].insert(action["index"], action["component"])
        elif action["action"] == "update_component":
            panel_name = action["panel_name"]
            if panel_name in self.panels:
                self.panels[panel_name]["components"][action["index"]] = action["old_component"]
        return True
    
    def redo(self):
        action = self.history.redo()
        if action is None:
            return False
        if action["action"] == "add_panel":
            self.panels[action["name"]] = {"title": action["title"], "size": action["size"], "components": []}
            self.current_panel = action["name"]
        elif action["action"] == "delete_panel":
            del self.panels[action["name"]]
            if self.current_panel == action["name"]:
                self.current_panel = None
        elif action["action"] == "add_component":
            panel_name = action["panel_name"]
            if panel_name in self.panels:
                self.panels[panel_name]["components"].append(action["component"])
        elif action["action"] == "delete_component":
            panel_name = action["panel_name"]
            if panel_name in self.panels:
                components = self.panels[panel_name]["components"]
                if action["index"] < len(components):
                    components.pop(action["index"])
        elif action["action"] == "update_component":
            panel_name = action["panel_name"]
            if panel_name in self.panels:
                self.panels[panel_name]["components"][action["index"]] = action["new_component"]
        return True
    
    def to_xml(self) -> ET.Element:
        resource = ET.Element("resource", {"version": "2.3.0.1"})
        for panel_name, panel_data in self.panels.items():
            panel_element = ET.SubElement(resource, "object", {"class": "okPanel", "name": panel_name})
            ET.SubElement(panel_element, "title").text = panel_data["title"]
            ET.SubElement(panel_element, "size").text = f"{panel_data['size'][0]},{panel_data['size'][1]}"
            for component in panel_data["components"]:
                panel_element.append(component.to_xml())
        return resource
    
    def export_to_file(self, file_path: str):
        xml_tree = self.to_xml()
        #indentation
        ET.indent(xml_tree, space="   ")
        xml_str = ET.tostring(xml_tree, encoding="unicode")
        xml_str = '<?xml version="1.0" encoding="ISO-8859-1"?>\n' + xml_str
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(xml_str)
    
    def import_from_file(self, file_path: str):
        try:
            tree = ET.parse(file_path)
            root = tree.getroot()
            self.panels.clear()
            self.current_panel = None
            self.history = HistoryManager()
            for panel_element in root.findall("object"):
                if panel_element.get("class") != "okPanel":
                    continue
                panel_name = panel_element.get("name")
                title = panel_element.find("title").text if panel_element.find("title") is not None else ""
                size_text = panel_element.find("size").text if panel_element.find("size") is not None else "400,300"
                size_parts = size_text.split(",")
                size = (int(size_parts[0]), int(size_parts[1])) if len(size_parts) == 2 else (400, 300)
                self.add_panel(panel_name, title, size)
                for component_element in panel_element:
                    if component_element.tag == "object":
                        try:
                            component = XFPComponent.from_xml(component_element)
                            self.add_component(component, panel_name)
                        except Exception as e:
                            print(f"Erreur lors du chargement du composant: {e}")
            return True
        except Exception as e:
            print(f"Erreur lors de l'import du fichier XFP: {e}")
            return False


# =============================================================================
# CLASSE POUR L'INTERFACE GRAPHIQUE
# =============================================================================

class XFPGUI:
    """Interface graphique pour créer des fichiers XFP."""
    
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Opal Kelly XFP Builder")
        self.root.geometry("1200x900")
        self.builder = XFPBuilder()
        self.current_component_type = tk.StringVar()
        self.current_panel_name = tk.StringVar()
        self.dragged_component = None
        self.drag_start_x = 0
        self.drag_start_y = 0
        self.selected_component_index = None
        self.selected_component = None
        self.setup_ui()
        self.builder.add_panel("panel1", "Main Panel", (800, 600))
        self.current_panel_name.set("panel1")
        self.preview_canvas.bind("<Button-1>", self.on_canvas_click)
        self.preview_canvas.bind("<B1-Motion>", self.on_canvas_drag)
        self.preview_canvas.bind("<ButtonRelease-1>", self.on_canvas_release)
    
    def setup_ui(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        tools_frame = ttk.Frame(main_frame)
        tools_frame.pack(side=tk.TOP, fill=tk.X, pady=5)
        ttk.Button(tools_frame, text="Annuler", command=self.undo).pack(side=tk.LEFT, padx=2)
        ttk.Button(tools_frame, text="Rétablir", command=self.redo).pack(side=tk.LEFT, padx=2)
        ttk.Button(tools_frame, text="Ouvrir XFP", command=self.open_xfp).pack(side=tk.LEFT, padx=2)
        ttk.Button(tools_frame, text="Exporter XFP", command=self.export_xfp).pack(side=tk.RIGHT, padx=2)
        
        component_frame = ttk.LabelFrame(main_frame, text="Ajouter un composant", padding="10")
        component_frame.pack(side=tk.LEFT, fill=tk.Y, padx=5, pady=5)
        component_types = sorted(XFPComponent.COMPONENT_TYPES.keys())
        ttk.Label(component_frame, text="Type de composant:").pack(anchor=tk.W)
        component_combobox = ttk.Combobox(component_frame, textvariable=self.current_component_type, values=component_types)
        component_combobox.pack(fill=tk.X, pady=5)
        component_combobox.set("okPushbutton")
        component_combobox.bind("<<ComboboxSelected>>", lambda _: self.current_component_type.set(component_combobox.get()))
        ttk.Button(component_frame, text="Ajouter", command=self.add_component_dialog).pack(fill=tk.X, pady=5)
        
        list_frame = ttk.LabelFrame(main_frame, text="Composants du panel", padding="10")
        list_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=False, padx=5, pady=5)
        list_frame.config(width=250)
        self.component_listbox = tk.Listbox(list_frame)
        self.component_listbox.pack(fill=tk.BOTH, expand=True)
        self.component_listbox.bind("<Double-1>", self.edit_component)
        button_frame = ttk.Frame(list_frame)
        button_frame.pack(fill=tk.X, pady=5)
        ttk.Button(button_frame, text="Modifier", command=self.edit_component).pack(side=tk.LEFT, padx=2)
        ttk.Button(button_frame, text="Supprimer", command=self.delete_component).pack(side=tk.LEFT, padx=2)
        
        panel_frame = ttk.LabelFrame(main_frame, text="Gestion des panels", padding="10")
        panel_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=5, pady=5)
        ttk.Label(panel_frame, text="Panel actuel:").pack(side=tk.LEFT)
        self.panel_combobox = ttk.Combobox(panel_frame, textvariable=self.current_panel_name, state="readonly")
        self.panel_combobox.pack(side=tk.LEFT, padx=5)
        self.panel_combobox.bind("<<ComboboxSelected>>", self.on_panel_selected)
        ttk.Button(panel_frame, text="Nouveau Panel", command=self.add_panel_dialog).pack(side=tk.LEFT, padx=5)
        ttk.Button(panel_frame, text="Modifier Panel", command=self.edit_panel_dialog).pack(side=tk.LEFT, padx=5)
        ttk.Button(panel_frame, text="Supprimer Panel", command=self.delete_panel_dialog).pack(side=tk.LEFT, padx=5)
        ttk.Button(panel_frame, text="Réorganiser Panels", command=self.reorder_panels_dialog).pack(side=tk.LEFT, padx=5)
        
        preview_frame = ttk.LabelFrame(main_frame, text="Prévisualisation (Glisser-déposer pour déplacer)", padding="10")
        preview_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        self.preview_canvas = tk.Canvas(preview_frame, bg="white", width=800, height=600, highlightthickness=1, highlightbackground="black")
        self.preview_canvas.pack(fill=tk.BOTH, expand=True)
        self.update_component_list()
        self.update_preview()
    
    def on_panel_selected(self, event=None):
        selected_panel = self.panel_combobox.get()
        if selected_panel in self.builder.panels:
            self.current_panel_name.set(selected_panel)
            self.builder.current_panel = selected_panel
            self.update_component_list()
            self.update_preview()
    
    def on_canvas_click(self, event):
        panel_name = self.current_panel_name.get()
        if panel_name not in self.builder.panels:
            return
        x, y = event.x, event.y
        components = self.builder.panels[panel_name]["components"]
        for i, component in enumerate(components):
            props = component.properties
            if "position" in props and "size" in props:
                cx, cy = props["position"]
                cw, ch = props["size"]
                if cx <= x <= cx + cw and cy <= y <= cy + ch:
                    self.selected_component_index = i
                    self.selected_component = component
                    self.drag_start_x = x
                    self.drag_start_y = y
                    self.component_listbox.selection_clear(0, tk.END)
                    self.component_listbox.selection_set(i)
                    self.component_listbox.see(i)
                    break
    
    def on_canvas_drag(self, event):
        if self.selected_component is None:
            return
        panel_name = self.current_panel_name.get()
        if panel_name not in self.builder.panels:
            return
        dx = event.x - self.drag_start_x
        dy = event.y - self.drag_start_y
        props = self.selected_component.properties
        if "position" in props:
             old_x, old_y = props["position"]
             self.selected_component["position"] = (old_x + dx, old_y + dy)
            #self.selected_component.x = old_x + dx
            #self.selected_component.y = old_y + dy
        self.drag_start_x = event.x
        self.drag_start_y = event.y
        self.update_preview()
    
    def on_canvas_release(self, event):
        if self.selected_component is None:
            return
        panel_name = self.current_panel_name.get()
        if panel_name not in self.builder.panels:
            return
        index = self.selected_component_index
        if index is not None and index < len(self.builder.panels[panel_name]["components"]):
            self.builder.update_component(index, self.selected_component, panel_name)
        self.selected_component = None
        self.selected_component_index = None
    
    def get_component_properties_for_dialog(self, component_type: str) -> Tuple[List[str], Dict[str, Any]]:
        required = XFPComponent.COMPONENT_TYPES[component_type].get("required", [])
        optional = XFPComponent.COMPONENT_TYPES[component_type].get("optional", [])
        defaults = XFPComponent.COMPONENT_TYPES[component_type].get("defaults", {})
        return required + optional, defaults
    
    def add_component_dialog(self):
        component_type = self.current_component_type.get()
        if not component_type:
            messagebox.showerror("Erreur", "Veuillez sélectionner un type de composant.")
            return
        dialog = tk.Toplevel(self.root)
        dialog.title(f"Ajouter un {component_type}")
        dialog.transient(self.root)
        dialog.grab_set()
        frame = ttk.Frame(dialog, padding="10")
        frame.pack(fill=tk.BOTH, expand=True)
        properties = {}
        all_props, defaults = self.get_component_properties_for_dialog(component_type)
        
        for prop in all_props:
            ttk.Label(frame, text=f"{prop}:").pack(anchor=tk.W)
            if prop == "options" and component_type == "okCombobox":
                options_frame = ttk.Frame(frame)
                options_frame.pack(fill=tk.X, pady=5)
                ttk.Label(options_frame, text="Nombre d'options:").pack(anchor=tk.W)
                num_options_entry = ttk.Entry(options_frame)
                num_options_entry.insert(0, "2")
                num_options_entry.pack(fill=tk.X, pady=2)
                entries_frame = ttk.Frame(options_frame)
                entries_frame.pack(fill=tk.X, pady=5)
                options_entries = []
                def update_options_entries():
                    nonlocal options_entries
                    for widget in entries_frame.winfo_children():
                        widget.destroy()
                    options_entries = []
                    try:
                        num_options = int(num_options_entry.get())
                    except ValueError:
                        num_options = 0
                    for i in range(num_options):
                        option_frame = ttk.Frame(entries_frame)
                        option_frame.pack(fill=tk.X, pady=2)
                        ttk.Label(option_frame, text="Value:").pack(side=tk.LEFT)
                        value_entry = ttk.Entry(option_frame, width=5)
                        value_entry.pack(side=tk.LEFT, padx=2)
                        value_entry.insert(0, str(i))
                        ttk.Label(option_frame, text="Text:").pack(side=tk.LEFT)
                        text_entry = ttk.Entry(option_frame)
                        text_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=2)
                        text_entry.insert(0, f"Item {i+1}")
                        options_entries.append((value_entry, text_entry))
                ttk.Button(options_frame, text="Mettre à jour", command=update_options_entries).pack(pady=2)
                update_options_entries()
                properties[prop] = (num_options_entry, options_entries)
            elif prop == "keys" and component_type == "okKeyPanel":
                keys_frame = ttk.Frame(frame)
                keys_frame.pack(fill=tk.X, pady=5)
                ttk.Label(keys_frame, text="Nombre de touches:").pack(anchor=tk.W)
                num_keys_entry = ttk.Entry(keys_frame)
                num_keys_entry.insert(0, "0")
                num_keys_entry.pack(fill=tk.X, pady=2)
                keys_entries_frame = ttk.Frame(keys_frame)
                keys_entries_frame.pack(fill=tk.X, pady=5)
                keys_entries = []
                def update_keys_entries():
                    nonlocal keys_entries
                    for widget in keys_entries_frame.winfo_children():
                        widget.destroy()
                    keys_entries = []
                    try:
                        num_keys = int(num_keys_entry.get())
                    except ValueError:
                        num_keys = 0
                    for i in range(num_keys):
                        key_frame = ttk.Frame(keys_entries_frame)
                        key_frame.pack(fill=tk.X, pady=2)
                        ttk.Label(key_frame, text="Type:").pack(side=tk.LEFT)
                        type_entry = ttk.Combobox(key_frame, values=["KeyButton", "KeyToggle", "KeyTrigger"], width=10)
                        type_entry.set("KeyButton")
                        type_entry.pack(side=tk.LEFT, padx=2)
                        ttk.Label(key_frame, text="Keycode:").pack(side=tk.LEFT)
                        keycode_entry = ttk.Entry(key_frame, width=10)
                        keycode_entry.pack(side=tk.LEFT, padx=2)
                        ttk.Label(key_frame, text="Endpoint:").pack(side=tk.LEFT)
                        endpoint_entry = ttk.Entry(key_frame, width=5)
                        endpoint_entry.insert(0, "0x00")
                        endpoint_entry.pack(side=tk.LEFT, padx=2)
                        ttk.Label(key_frame, text="Bit:").pack(side=tk.LEFT)
                        bit_entry = ttk.Entry(key_frame, width=3)
                        bit_entry.insert(0, "0")
                        bit_entry.pack(side=tk.LEFT, padx=2)
                        ttk.Label(key_frame, text="Up:").pack(side=tk.LEFT)
                        up_var = tk.BooleanVar()
                        up_check = ttk.Checkbutton(key_frame, variable=up_var)
                        up_check.pack(side=tk.LEFT, padx=2)
                        keys_entries.append((type_entry, keycode_entry, endpoint_entry, bit_entry, up_var))
                ttk.Button(keys_frame, text="Mettre à jour", command=update_keys_entries).pack(pady=2)
                update_keys_entries()
                properties[prop] = (num_keys_entry, keys_entries)
            elif prop == "triggers" and component_type in ["okTriggerLog", "okTriggerMessage"]:
                triggers_frame = ttk.Frame(frame)
                triggers_frame.pack(fill=tk.X, pady=5)
                ttk.Label(triggers_frame, text="Nombre de triggers:").pack(anchor=tk.W)
                num_triggers_entry = ttk.Entry(triggers_frame)
                num_triggers_entry.insert(0, "1")
                num_triggers_entry.pack(fill=tk.X, pady=2)
                triggers_entries_frame = ttk.Frame(triggers_frame)
                triggers_entries_frame.pack(fill=tk.X, pady=5)
                triggers_entries = []
                def update_triggers_entries():
                    nonlocal triggers_entries
                    for widget in triggers_entries_frame.winfo_children():
                        widget.destroy()
                    triggers_entries = []
                    try:
                        num_triggers = int(num_triggers_entry.get())
                    except ValueError:
                        num_triggers = 0
                    for i in range(num_triggers):
                        trigger_frame = ttk.Frame(triggers_entries_frame)
                        trigger_frame.pack(fill=tk.X, pady=2)
                        ttk.Label(trigger_frame, text="Endpoint:").pack(side=tk.LEFT)
                        endpoint_entry = ttk.Entry(trigger_frame, width=5)
                        endpoint_entry.insert(0, "0x00")
                        endpoint_entry.pack(side=tk.LEFT, padx=2)
                        ttk.Label(trigger_frame, text="Bit:").pack(side=tk.LEFT)
                        bit_entry = ttk.Entry(trigger_frame, width=3)
                        bit_entry.insert(0, "0")
                        bit_entry.pack(side=tk.LEFT, padx=2)
                        ttk.Label(trigger_frame, text="Message:").pack(side=tk.LEFT)
                        message_entry = ttk.Entry(trigger_frame)
                        message_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=2)
                        if component_type == "okTriggerMessage":
                            ttk.Label(trigger_frame, text="Delay:").pack(side=tk.LEFT)
                            delay_entry = ttk.Entry(trigger_frame, width=5)
                            delay_entry.insert(0, "0.5")
                            delay_entry.pack(side=tk.LEFT, padx=2)
                            ttk.Label(trigger_frame, text="Background:").pack(side=tk.LEFT)
                            background_entry = ttk.Entry(trigger_frame, width=7)
                            background_entry.insert(0, "#ff0000")
                            background_entry.pack(side=tk.LEFT, padx=2)
                            ttk.Label(trigger_frame, text="Foreground:").pack(side=tk.LEFT)
                            foreground_entry = ttk.Entry(trigger_frame, width=7)
                            foreground_entry.insert(0, "#ffffff")
                            foreground_entry.pack(side=tk.LEFT, padx=2)
                            triggers_entries.append((endpoint_entry, bit_entry, message_entry, delay_entry, background_entry, foreground_entry))
                        else:
                            triggers_entries.append((endpoint_entry, bit_entry, message_entry))
                ttk.Button(triggers_frame, text="Mettre à jour", command=update_triggers_entries).pack(pady=2)
                update_triggers_entries()
                properties[prop] = (num_triggers_entry, triggers_entries)
            elif prop in ["divider1", "divider2"] and component_type == "okPLL22150":
                divider_frame = ttk.Frame(frame)
                divider_frame.pack(fill=tk.X, pady=5)
                ttk.Label(divider_frame, text="Source:").pack(side=tk.LEFT)
                source_entry = ttk.Combobox(divider_frame, values=XFPComponent.PLL_SOURCES, width=5)
                source_entry.set(defaults.get(prop, {}).get("source", "vco"))
                source_entry.pack(side=tk.LEFT, padx=2)
                ttk.Label(divider_frame, text="Valeur:").pack(side=tk.LEFT)
                value_entry = ttk.Entry(divider_frame, width=5)
                value_entry.insert(0, str(defaults.get(prop, {}).get("value", 8)))
                value_entry.pack(side=tk.LEFT, padx=2)
                properties[prop] = (source_entry, value_entry)
            elif prop.startswith("output") and component_type == "okPLL22150":
                output_frame = ttk.Frame(frame)
                output_frame.pack(fill=tk.X, pady=5)
                ttk.Label(output_frame, text="Source:").pack(side=tk.LEFT)
                source_entry = ttk.Combobox(output_frame, values=XFPComponent.OUTPUT_SOURCES_PLL22150, width=10)
                source_entry.set(defaults.get(prop, {}).get("source", "off"))
                source_entry.pack(side=tk.LEFT, padx=2)
                ttk.Label(output_frame, text="Valeur:").pack(side=tk.LEFT)
                value_entry = ttk.Combobox(output_frame, values=["on", "off"], width=5)
                value_entry.set(defaults.get(prop, {}).get("value", "off"))
                value_entry.pack(side=tk.LEFT, padx=2)
                properties[prop] = (source_entry, value_entry)
            elif prop in ["pll0", "pll1"] and component_type == "okPLL22393":
                pll_frame = ttk.Frame(frame)
                pll_frame.pack(fill=tk.X, pady=5)
                ttk.Label(pll_frame, text="P:").pack(side=tk.LEFT)
                p_entry = ttk.Entry(pll_frame, width=5)
                p_entry.insert(0, str(defaults.get(prop, {}).get("p", 0)))
                p_entry.pack(side=tk.LEFT, padx=2)
                ttk.Label(pll_frame, text="Q:").pack(side=tk.LEFT)
                q_entry = ttk.Entry(pll_frame, width=5)
                q_entry.insert(0, str(defaults.get(prop, {}).get("q", 0)))
                q_entry.pack(side=tk.LEFT, padx=2)
                properties[prop] = (p_entry, q_entry)
            elif prop.startswith("output") and component_type == "okPLL22393":
                output_frame = ttk.Frame(frame)
                output_frame.pack(fill=tk.X, pady=5)
                ttk.Label(output_frame, text="Source:").pack(side=tk.LEFT)
                source_entry = ttk.Combobox(output_frame, values=XFPComponent.OUTPUT_SOURCES_PLL22393, width=10)
                source_entry.set(defaults.get(prop, {}).get("source", "off"))
                source_entry.pack(side=tk.LEFT, padx=2)
                ttk.Label(output_frame, text="Divider:").pack(side=tk.LEFT)
                divider_entry = ttk.Entry(output_frame, width=5)
                divider_entry.insert(0, str(defaults.get(prop, {}).get("divider", 1)))
                divider_entry.pack(side=tk.LEFT, padx=2)
                ttk.Label(output_frame, text="Valeur:").pack(side=tk.LEFT)
                value_entry = ttk.Combobox(output_frame, values=["on", "off"], width=5)
                value_entry.set(defaults.get(prop, {}).get("value", "off"))
                value_entry.pack(side=tk.LEFT, padx=2)
                properties[prop] = (source_entry, divider_entry, value_entry)
            elif prop in ["p", "q"] and component_type == "okPLL22150":
                entry = ttk.Entry(frame)
                entry.insert(0, str(defaults.get(prop, 0)))
                entry.pack(fill=tk.X, pady=2)
                properties[prop] = entry
            elif prop in ["position", "size"]:
                entry = ttk.Entry(frame)
                default_value = defaults.get(prop, (0, 0))
                entry.insert(0, ",".join(map(str, default_value)))
                entry.pack(fill=tk.X, pady=2)
                properties[prop] = entry
            elif prop == "color":
                entry = ttk.Entry(frame)
                entry.insert(0, defaults.get(prop, "#00ff00"))
                entry.pack(fill=tk.X, pady=2)
                properties[prop] = entry
            elif prop == "style" and component_type == "okLED":
                entry = ttk.Combobox(frame, values=XFPComponent.LED_STYLES)
                entry.set(defaults.get(prop, "SQUARE"))
                entry.pack(fill=tk.X, pady=2)
                properties[prop] = entry
            elif prop == "style" and component_type == "okSlider":
                entry = ttk.Combobox(frame, values=XFPComponent.SLIDER_STYLES)
                entry.set(defaults.get(prop, ""))
                entry.pack(fill=tk.X, pady=2)
                properties[prop] = entry
            elif prop == "style" and component_type == "okGauge":
                entry = ttk.Combobox(frame, values=XFPComponent.GAUGE_STYLES)
                entry.set(defaults.get(prop, "HORIZONTAL"))
                entry.pack(fill=tk.X, pady=2)
                properties[prop] = entry
            elif prop == "label" and component_type == "okLED":
                label_frame = ttk.Frame(frame)
                label_frame.pack(fill=tk.X, pady=5)
                ttk.Label(label_frame, text="Texte:").pack(side=tk.LEFT)
                text_entry = ttk.Entry(label_frame)
                text_entry.insert(0, defaults.get(prop, {}).get("text", ""))
                text_entry.pack(side=tk.LEFT, padx=5)
                ttk.Label(label_frame, text="Align:").pack(side=tk.LEFT)
                align_entry = ttk.Combobox(label_frame, values=XFPComponent.LED_ALIGN_OPTIONS, width=8)
                align_entry.set(defaults.get(prop, {}).get("align", "bottom"))
                align_entry.pack(side=tk.LEFT, padx=5)
                properties[prop] = (text_entry, align_entry)
            elif prop in ["minvalue", "maxvalue", "value", "range", "length"]:
                entry = ttk.Entry(frame)
                entry.insert(0, str(defaults.get(prop, 0)))
                entry.pack(fill=tk.X, pady=2)
                properties[prop] = entry
            elif prop in ["starttrigger", "donetrigger"]:
                trigger_frame = ttk.Frame(frame)
                trigger_frame.pack(fill=tk.X, pady=5)
                ttk.Label(trigger_frame, text="Endpoint:").pack(side=tk.LEFT)
                endpoint_entry = ttk.Entry(trigger_frame, width=5)
                endpoint_entry.insert(0, defaults.get(prop, {}).get("endpoint", "0x00"))
                endpoint_entry.pack(side=tk.LEFT, padx=2)
                ttk.Label(trigger_frame, text="Bit:").pack(side=tk.LEFT)
                bit_entry = ttk.Entry(trigger_frame, width=3)
                bit_entry.insert(0, str(defaults.get(prop, {}).get("bit", 0)))
                bit_entry.pack(side=tk.LEFT, padx=2)
                properties[prop] = (endpoint_entry, bit_entry)
            elif prop == "append":
                append_var = tk.BooleanVar()
                append_check = ttk.Checkbutton(frame, text="Append", variable=append_var)
                append_check.pack(fill=tk.X, pady=2)
                properties[prop] = append_var
            elif prop == "filename":
                entry = ttk.Entry(frame)
                entry.insert(0, defaults.get(prop, ""))
                entry.pack(fill=tk.X, pady=2)
                properties[prop] = entry
            elif prop == "tooltip":
                entry = ttk.Entry(frame)
                entry.insert(0, defaults.get(prop, ""))
                entry.pack(fill=tk.X, pady=2)
                properties[prop] = entry
            else:
                entry = ttk.Entry(frame)
                entry.insert(0, str(defaults.get(prop, "")))
                entry.pack(fill=tk.X, pady=2)
                properties[prop] = entry
        
        def on_submit():
            try:
                kwargs = {}
                for prop, widget in properties.items():
                    if prop == "options":
                        num_options_entry, options_entries = widget
                        options = []
                        for value_entry, text_entry in options_entries:
                            options.append({"value": value_entry.get(), "text": text_entry.get()})
                        kwargs[prop] = options
                    elif prop == "keys":
                        num_keys_entry, keys_entries = widget
                        keys = []
                        for type_entry, keycode_entry, endpoint_entry, bit_entry, up_var in keys_entries:
                            keys.append({
                                "type": type_entry.get(),
                                "keycode": keycode_entry.get(),
                                "endpoint": endpoint_entry.get(),
                                "bit": int(bit_entry.get()),
                                "up": up_var.get()
                            })
                        kwargs[prop] = keys
                    elif prop == "triggers":
                        num_triggers_entry, triggers_entries = widget
                        triggers = []
                        for trigger_data in triggers_entries:
                            if component_type == "okTriggerMessage":
                                endpoint_entry, bit_entry, message_entry, delay_entry, background_entry, foreground_entry = trigger_data
                                triggers.append({
                                    "endpoint": endpoint_entry.get(),
                                    "bit": int(bit_entry.get()),
                                    "message": message_entry.get(),
                                    "delay": float(delay_entry.get()),
                                    "background": background_entry.get(),
                                    "foreground": foreground_entry.get()
                                })
                            else:
                                endpoint_entry, bit_entry, message_entry = trigger_data
                                triggers.append({
                                    "endpoint": endpoint_entry.get(),
                                    "bit": int(bit_entry.get()),
                                    "message": message_entry.get()
                                })
                        kwargs[prop] = triggers
                    elif prop in ["divider1", "divider2"] and component_type == "okPLL22150":
                        source_entry, value_entry = widget
                        kwargs[prop] = {"source": source_entry.get(), "value": int(value_entry.get())}
                    elif prop.startswith("output") and component_type == "okPLL22150":
                        source_entry, value_entry = widget
                        kwargs[prop] = {"source": source_entry.get(), "value": value_entry.get()}
                    elif prop in ["pll0", "pll1"] and component_type == "okPLL22393":
                        p_entry, q_entry = widget
                        kwargs[prop] = {"p": int(p_entry.get()), "q": int(q_entry.get())}
                    elif prop.startswith("output") and component_type == "okPLL22393":
                        source_entry, divider_entry, value_entry = widget
                        kwargs[prop] = {
                            "source": source_entry.get(),
                            "divider": int(divider_entry.get()),
                            "value": value_entry.get()
                        }
                    elif prop in ["p", "q"] and component_type == "okPLL22150":
                        kwargs[prop] = int(widget.get())
                    elif prop in ["position", "size"]:
                        parts = widget.get().split(",")
                        if len(parts) != 2:
                            raise ValueError(f"Format invalide pour {prop}. Utilisez 'x,y' ou 'width,height'.")
                        kwargs[prop] = tuple(map(int, parts))
                    elif prop == "endpoint":
                        if not is_valid_hex(widget.get()):
                            raise ValueError(f"L'endpoint doit être au format hexadécimal (ex: 0x20).")
                        kwargs[prop] = widget.get()
                    elif prop == "bit":
                        if not is_valid_bit(widget.get()):
                            raise ValueError(f"Le bit doit être un entier entre 0 et 15.")
                        kwargs[prop] = int(widget.get())
                    elif prop == "color":
                        if not is_valid_color(widget.get()):
                            raise ValueError(f"La couleur doit être au format #RRGGBB.")
                        kwargs[prop] = widget.get()
                    elif prop in ["minvalue", "maxvalue", "value", "range", "length"]:
                        if not is_valid_number(widget.get(), min_val=0):
                            raise ValueError(f"{prop} doit être un nombre entier positif.")
                        kwargs[prop] = int(widget.get())
                    elif prop == "radix":
                        radix_name = widget.get().upper()
                        radix_map = {v: k for k, v in XFPComponent.RADIX_DISPLAY_NAMES.items()}
                        kwargs[prop] = radix_map.get(radix_name, 16)
                    elif prop == "style":
                        kwargs[prop] = widget.get()
                    elif prop == "label" and component_type == "okLED":
                        text_entry, align_entry = widget
                        kwargs[prop] = {"text": text_entry.get(), "align": align_entry.get()}
                    elif prop in ["starttrigger", "donetrigger"]:
                        endpoint_entry, bit_entry = widget
                        kwargs[prop] = {"endpoint": endpoint_entry.get(), "bit": int(bit_entry.get())}
                    elif prop == "append":
                        kwargs[prop] = widget.get()
                    elif prop == "filename":
                        kwargs[prop] = widget.get()
                    elif prop == "tooltip":
                        kwargs[prop] = widget.get()
                    else:
                        kwargs[prop] = widget.get()
                #test factory
                component = ComponentFactory.create(component_type, **kwargs)
                #component = XFPComponent(component_type, **kwargs)
                self.builder.add_component(component)
                self.update_component_list()
                self.update_preview()
                dialog.destroy()
            except Exception as e:
                messagebox.showerror("Erreur", str(e))
        
        ttk.Button(frame, text="Valider", command=on_submit).pack(side=tk.RIGHT, pady=10)
        ttk.Button(frame, text="Annuler", command=dialog.destroy).pack(side=tk.LEFT, pady=10)
    
    def edit_component(self, event=None):
        selection = self.component_listbox.curselection()
        if not selection:
            messagebox.showerror("Erreur", "Veuillez sélectionner un composant à modifier.")
            return
        index = selection[0]
        panel_name = self.current_panel_name.get()
        component = self.builder.panels[panel_name]["components"][index]
        dialog = tk.Toplevel(self.root)
        dialog.title(f"Modifier {component.component_type}")
        dialog.transient(self.root)
        dialog.grab_set()
        frame = ttk.Frame(dialog, padding="10")
        frame.pack(fill=tk.BOTH, expand=True)
        properties = {}
        all_props, defaults = self.get_component_properties_for_dialog(component.component_type)
        
        for prop in all_props:
            ttk.Label(frame, text=f"{prop}:").pack(anchor=tk.W)
            if prop == "options" and component.component_type == "okCombobox":
                options_frame = ttk.Frame(frame)
                options_frame.pack(fill=tk.X, pady=5)
                ttk.Label(options_frame, text="Nombre d'options:").pack(anchor=tk.W)
                num_options_entry = ttk.Entry(options_frame)
                num_options = len(component.properties.get("options", []))
                num_options_entry.insert(0, str(num_options))
                num_options_entry.pack(fill=tk.X, pady=2)
                entries_frame = ttk.Frame(options_frame)
                entries_frame.pack(fill=tk.X, pady=5)
                options_entries = []
                def update_options_entries():
                    nonlocal options_entries
                    for widget in entries_frame.winfo_children():
                        widget.destroy()
                    options_entries = []
                    try:
                        num_options = int(num_options_entry.get())
                    except ValueError:
                        num_options = 0
                    existing_options = component.properties.get("options", [])
                    for i in range(num_options):
                        option_frame = ttk.Frame(entries_frame)
                        option_frame.pack(fill=tk.X, pady=2)
                        ttk.Label(option_frame, text="Value:").pack(side=tk.LEFT)
                        value_entry = ttk.Entry(option_frame, width=5)
                        value_entry.pack(side=tk.LEFT, padx=2)
                        if i < len(existing_options):
                            value_entry.insert(0, existing_options[i].get("value", str(i)))
                        else:
                            value_entry.insert(0, str(i))
                        ttk.Label(option_frame, text="Text:").pack(side=tk.LEFT)
                        text_entry = ttk.Entry(option_frame)
                        text_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=2)
                        if i < len(existing_options):
                            text_entry.insert(0, existing_options[i].get("text", f"Item {i+1}"))
                        else:
                            text_entry.insert(0, f"Item {i+1}")
                        options_entries.append((value_entry, text_entry))
                ttk.Button(options_frame, text="Mettre à jour", command=update_options_entries).pack(pady=2)
                update_options_entries()
                properties[prop] = (num_options_entry, options_entries)
            elif prop == "keys" and component.component_type == "okKeyPanel":
                keys_frame = ttk.Frame(frame)
                keys_frame.pack(fill=tk.X, pady=5)
                ttk.Label(keys_frame, text="Nombre de touches:").pack(anchor=tk.W)
                num_keys_entry = ttk.Entry(keys_frame)
                num_keys = len(component.properties.get("keys", []))
                num_keys_entry.insert(0, str(num_keys))
                num_keys_entry.pack(fill=tk.X, pady=2)
                keys_entries_frame = ttk.Frame(keys_frame)
                keys_entries_frame.pack(fill=tk.X, pady=5)
                keys_entries = []
                def update_keys_entries():
                    nonlocal keys_entries
                    for widget in keys_entries_frame.winfo_children():
                        widget.destroy()
                    keys_entries = []
                    try:
                        num_keys = int(num_keys_entry.get())
                    except ValueError:
                        num_keys = 0
                    existing_keys = component.properties.get("keys", [])
                    for i in range(num_keys):
                        key_frame = ttk.Frame(keys_entries_frame)
                        key_frame.pack(fill=tk.X, pady=2)
                        ttk.Label(key_frame, text="Type:").pack(side=tk.LEFT)
                        type_entry = ttk.Combobox(key_frame, values=["KeyButton", "KeyToggle", "KeyTrigger"], width=10)
                        type_entry.pack(side=tk.LEFT, padx=2)
                        if i < len(existing_keys):
                            type_entry.set(existing_keys[i].get("type", "KeyButton"))
                        ttk.Label(key_frame, text="Keycode:").pack(side=tk.LEFT)
                        keycode_entry = ttk.Entry(key_frame, width=10)
                        keycode_entry.pack(side=tk.LEFT, padx=2)
                        if i < len(existing_keys):
                            keycode_entry.insert(0, existing_keys[i].get("keycode", ""))
                        ttk.Label(key_frame, text="Endpoint:").pack(side=tk.LEFT)
                        endpoint_entry = ttk.Entry(key_frame, width=5)
                        endpoint_entry.pack(side=tk.LEFT, padx=2)
                        if i < len(existing_keys):
                            endpoint_entry.insert(0, existing_keys[i].get("endpoint", "0x00"))
                        ttk.Label(key_frame, text="Bit:").pack(side=tk.LEFT)
                        bit_entry = ttk.Entry(key_frame, width=3)
                        bit_entry.pack(side=tk.LEFT, padx=2)
                        if i < len(existing_keys):
                            bit_entry.insert(0, str(existing_keys[i].get("bit", 0)))
                        ttk.Label(key_frame, text="Up:").pack(side=tk.LEFT)
                        up_var = tk.BooleanVar()
                        up_check = ttk.Checkbutton(key_frame, variable=up_var)
                        up_check.pack(side=tk.LEFT, padx=2)
                        if i < len(existing_keys):
                            up_var.set(existing_keys[i].get("up", False))
                        keys_entries.append((type_entry, keycode_entry, endpoint_entry, bit_entry, up_var))
                ttk.Button(keys_frame, text="Mettre à jour", command=update_keys_entries).pack(pady=2)
                update_keys_entries()
                properties[prop] = (num_keys_entry, keys_entries)
            elif prop == "triggers" and component.component_type in ["okTriggerLog", "okTriggerMessage"]:
                triggers_frame = ttk.Frame(frame)
                triggers_frame.pack(fill=tk.X, pady=5)
                ttk.Label(triggers_frame, text="Nombre de triggers:").pack(anchor=tk.W)
                num_triggers_entry = ttk.Entry(triggers_frame)
                num_triggers = len(component.properties.get("triggers", []))
                num_triggers_entry.insert(0, str(num_triggers))
                num_triggers_entry.pack(fill=tk.X, pady=2)
                triggers_entries_frame = ttk.Frame(triggers_frame)
                triggers_entries_frame.pack(fill=tk.X, pady=5)
                triggers_entries = []
                def update_triggers_entries():
                    nonlocal triggers_entries
                    for widget in triggers_entries_frame.winfo_children():
                        widget.destroy()
                    triggers_entries = []
                    try:
                        num_triggers = int(num_triggers_entry.get())
                    except ValueError:
                        num_triggers = 0
                    existing_triggers = component.properties.get("triggers", [])
                    for i in range(num_triggers):
                        trigger_frame = ttk.Frame(triggers_entries_frame)
                        trigger_frame.pack(fill=tk.X, pady=2)
                        ttk.Label(trigger_frame, text="Endpoint:").pack(side=tk.LEFT)
                        endpoint_entry = ttk.Entry(trigger_frame, width=5)
                        endpoint_entry.pack(side=tk.LEFT, padx=2)
                        if i < len(existing_triggers):
                            endpoint_entry.insert(0, existing_triggers[i].get("endpoint", "0x00"))
                        ttk.Label(trigger_frame, text="Bit:").pack(side=tk.LEFT)
                        bit_entry = ttk.Entry(trigger_frame, width=3)
                        bit_entry.pack(side=tk.LEFT, padx=2)
                        if i < len(existing_triggers):
                            bit_entry.insert(0, str(existing_triggers[i].get("bit", 0)))
                        ttk.Label(trigger_frame, text="Message:").pack(side=tk.LEFT)
                        message_entry = ttk.Entry(trigger_frame)
                        message_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=2)
                        if i < len(existing_triggers):
                            message_entry.insert(0, existing_triggers[i].get("message", ""))
                        if component.component_type == "okTriggerMessage":
                            ttk.Label(trigger_frame, text="Delay:").pack(side=tk.LEFT)
                            delay_entry = ttk.Entry(trigger_frame, width=5)
                            delay_entry.pack(side=tk.LEFT, padx=2)
                            if i < len(existing_triggers):
                                delay_entry.insert(0, str(existing_triggers[i].get("delay", 0.5)))
                            ttk.Label(trigger_frame, text="Background:").pack(side=tk.LEFT)
                            background_entry = ttk.Entry(trigger_frame, width=7)
                            background_entry.pack(side=tk.LEFT, padx=2)
                            if i < len(existing_triggers):
                                background_entry.insert(0, existing_triggers[i].get("background", "#ff0000"))
                            ttk.Label(trigger_frame, text="Foreground:").pack(side=tk.LEFT)
                            foreground_entry = ttk.Entry(trigger_frame, width=7)
                            foreground_entry.pack(side=tk.LEFT, padx=2)
                            if i < len(existing_triggers):
                                foreground_entry.insert(0, existing_triggers[i].get("foreground", "#ffffff"))
                            triggers_entries.append((endpoint_entry, bit_entry, message_entry, delay_entry, background_entry, foreground_entry))
                        else:
                            triggers_entries.append((endpoint_entry, bit_entry, message_entry))
                ttk.Button(triggers_frame, text="Mettre à jour", command=update_triggers_entries).pack(pady=2)
                update_triggers_entries()
                properties[prop] = (num_triggers_entry, triggers_entries)
            elif prop in ["divider1", "divider2"] and component.component_type == "okPLL22150":
                divider_frame = ttk.Frame(frame)
                divider_frame.pack(fill=tk.X, pady=5)
                ttk.Label(divider_frame, text="Source:").pack(side=tk.LEFT)
                source_entry = ttk.Combobox(divider_frame, values=XFPComponent.PLL_SOURCES, width=5)
                source_entry.set(component.properties.get(prop, {}).get("source", "vco"))
                source_entry.pack(side=tk.LEFT, padx=2)
                ttk.Label(divider_frame, text="Valeur:").pack(side=tk.LEFT)
                value_entry = ttk.Entry(divider_frame, width=5)
                value_entry.insert(0, str(component.properties.get(prop, {}).get("value", 8)))
                value_entry.pack(side=tk.LEFT, padx=2)
                properties[prop] = (source_entry, value_entry)
            elif prop.startswith("output") and component.component_type == "okPLL22150":
                output_frame = ttk.Frame(frame)
                output_frame.pack(fill=tk.X, pady=5)
                ttk.Label(output_frame, text="Source:").pack(side=tk.LEFT)
                source_entry = ttk.Combobox(output_frame, values=XFPComponent.OUTPUT_SOURCES_PLL22150, width=10)
                source_entry.set(component.properties.get(prop, {}).get("source", "off"))
                source_entry.pack(side=tk.LEFT, padx=2)
                ttk.Label(output_frame, text="Valeur:").pack(side=tk.LEFT)
                value_entry = ttk.Combobox(output_frame, values=["on", "off"], width=5)
                value_entry.set(component.properties.get(prop, {}).get("value", "off"))
                value_entry.pack(side=tk.LEFT, padx=2)
                properties[prop] = (source_entry, value_entry)
            elif prop in ["pll0", "pll1"] and component.component_type == "okPLL22393":
                pll_frame = ttk.Frame(frame)
                pll_frame.pack(fill=tk.X, pady=5)
                ttk.Label(pll_frame, text="P:").pack(side=tk.LEFT)
                p_entry = ttk.Entry(pll_frame, width=5)
                p_entry.pack(side=tk.LEFT, padx=2)
                p_entry.insert(0, str(component.properties.get(prop, {}).get("p", 0)))
                ttk.Label(pll_frame, text="Q:").pack(side=tk.LEFT)
                q_entry = ttk.Entry(pll_frame, width=5)
                q_entry.pack(side=tk.LEFT, padx=2)
                q_entry.insert(0, str(component.properties.get(prop, {}).get("q", 0)))
                properties[prop] = (p_entry, q_entry)
            elif prop.startswith("output") and component.component_type == "okPLL22393":
                output_frame = ttk.Frame(frame)
                output_frame.pack(fill=tk.X, pady=5)
                ttk.Label(output_frame, text="Source:").pack(side=tk.LEFT)
                source_entry = ttk.Combobox(output_frame, values=XFPComponent.OUTPUT_SOURCES_PLL22393, width=10)
                source_entry.set(component.properties.get(prop, {}).get("source", "off"))
                source_entry.pack(side=tk.LEFT, padx=2)
                ttk.Label(output_frame, text="Divider:").pack(side=tk.LEFT)
                divider_entry = ttk.Entry(output_frame, width=5)
                divider_entry.pack(side=tk.LEFT, padx=2)
                divider_entry.insert(0, str(component.properties.get(prop, {}).get("divider", 1)))
                ttk.Label(output_frame, text="Valeur:").pack(side=tk.LEFT)
                value_entry = ttk.Combobox(output_frame, values=["on", "off"], width=5)
                value_entry.set(component.properties.get(prop, {}).get("value", "off"))
                value_entry.pack(side=tk.LEFT, padx=2)
                properties[prop] = (source_entry, divider_entry, value_entry)
            elif prop in ["p", "q"] and component.component_type == "okPLL22150":
                entry = ttk.Entry(frame)
                entry.insert(0, str(component.properties.get(prop, 0)))
                entry.pack(fill=tk.X, pady=2)
                properties[prop] = entry
            elif prop in ["position", "size"]:
                entry = ttk.Entry(frame)
                value = component.properties.get(prop, (0, 0))
                entry.insert(0, ",".join(map(str, value)))
                entry.pack(fill=tk.X, pady=2)
                properties[prop] = entry
            elif prop == "color":
                entry = ttk.Entry(frame)
                entry.insert(0, component.properties.get(prop, "#00ff00"))
                entry.pack(fill=tk.X, pady=2)
                properties[prop] = entry
            elif prop == "style" and component.component_type == "okLED":
                entry = ttk.Combobox(frame, values=XFPComponent.LED_STYLES)
                entry.set(component.properties.get(prop, "SQUARE"))
                entry.pack(fill=tk.X, pady=2)
                properties[prop] = entry
            elif prop == "style" and component.component_type == "okSlider":
                entry = ttk.Combobox(frame, values=XFPComponent.SLIDER_STYLES)
                entry.set(component.properties.get(prop, ""))
                entry.pack(fill=tk.X, pady=2)
                properties[prop] = entry
            elif prop == "style" and component.component_type == "okGauge":
                entry = ttk.Combobox(frame, values=XFPComponent.GAUGE_STYLES)
                entry.set(component.properties.get(prop, "HORIZONTAL"))
                entry.pack(fill=tk.X, pady=2)
                properties[prop] = entry
            elif prop == "label" and component.component_type == "okLED":
                label_frame = ttk.Frame(frame)
                label_frame.pack(fill=tk.X, pady=5)
                ttk.Label(label_frame, text="Texte:").pack(side=tk.LEFT)
                text_entry = ttk.Entry(label_frame)
                text_entry.pack(side=tk.LEFT, padx=5)
                text_entry.insert(0, component.properties.get(prop, {}).get("text", ""))
                ttk.Label(label_frame, text="Align:").pack(side=tk.LEFT)
                align_entry = ttk.Combobox(label_frame, values=XFPComponent.LED_ALIGN_OPTIONS, width=8)
                align_entry.pack(side=tk.LEFT, padx=5)
                align_entry.set(component.properties.get(prop, {}).get("align", "bottom"))
                properties[prop] = (text_entry, align_entry)
            elif prop in ["minvalue", "maxvalue", "value", "range", "length"]:
                entry = ttk.Entry(frame)
                entry.insert(0, str(component.properties.get(prop, 0)))
                entry.pack(fill=tk.X, pady=2)
                properties[prop] = entry
            elif prop in ["starttrigger", "donetrigger"]:
                trigger_frame = ttk.Frame(frame)
                trigger_frame.pack(fill=tk.X, pady=5)
                ttk.Label(trigger_frame, text="Endpoint:").pack(side=tk.LEFT)
                endpoint_entry = ttk.Entry(trigger_frame, width=5)
                endpoint_entry.pack(side=tk.LEFT, padx=2)
                endpoint_entry.insert(0, component.properties.get(prop, {}).get("endpoint", "0x00"))
                ttk.Label(trigger_frame, text="Bit:").pack(side=tk.LEFT)
                bit_entry = ttk.Entry(trigger_frame, width=3)
                bit_entry.pack(side=tk.LEFT, padx=2)
                bit_entry.insert(0, str(component.properties.get(prop, {}).get("bit", 0)))
                properties[prop] = (endpoint_entry, bit_entry)
            elif prop == "append":
                append_var = tk.BooleanVar()
                append_check = ttk.Checkbutton(frame, text="Append", variable=append_var)
                append_check.pack(fill=tk.X, pady=2)
                append_var.set(component.properties.get(prop, False))
                properties[prop] = append_var
            elif prop == "filename":
                entry = ttk.Entry(frame)
                entry.insert(0, component.properties.get(prop, ""))
                entry.pack(fill=tk.X, pady=2)
                properties[prop] = entry
            elif prop == "tooltip":
                entry = ttk.Entry(frame)
                entry.insert(0, component.properties.get(prop, ""))
                entry.pack(fill=tk.X, pady=2)
                properties[prop] = entry
            else:
                entry = ttk.Entry(frame)
                entry.insert(0, str(component.properties.get(prop, "")))
                entry.pack(fill=tk.X, pady=2)
                properties[prop] = entry
        
        def on_submit():
            try:
                kwargs = {}
                for prop, widget in properties.items():
                    if prop == "options":
                        num_options_entry, options_entries = widget
                        options = []
                        for value_entry, text_entry in options_entries:
                            options.append({"value": value_entry.get(), "text": text_entry.get()})
                        kwargs[prop] = options
                    elif prop == "keys":
                        num_keys_entry, keys_entries = widget
                        keys = []
                        for type_entry, keycode_entry, endpoint_entry, bit_entry, up_var in keys_entries:
                            keys.append({
                                "type": type_entry.get(),
                                "keycode": keycode_entry.get(),
                                "endpoint": endpoint_entry.get(),
                                "bit": int(bit_entry.get()),
                                "up": up_var.get()
                            })
                        kwargs[prop] = keys
                    elif prop == "triggers":
                        num_triggers_entry, triggers_entries = widget
                        triggers = []
                        for trigger_data in triggers_entries:
                            if component.component_type == "okTriggerMessage":
                                endpoint_entry, bit_entry, message_entry, delay_entry, background_entry, foreground_entry = trigger_data
                                triggers.append({
                                    "endpoint": endpoint_entry.get(),
                                    "bit": int(bit_entry.get()),
                                    "message": message_entry.get(),
                                    "delay": float(delay_entry.get()),
                                    "background": background_entry.get(),
                                    "foreground": foreground_entry.get()
                                })
                            else:
                                endpoint_entry, bit_entry, message_entry = trigger_data
                                triggers.append({
                                    "endpoint": endpoint_entry.get(),
                                    "bit": int(bit_entry.get()),
                                    "message": message_entry.get()
                                })
                        kwargs[prop] = triggers
                    elif prop in ["divider1", "divider2"] and component.component_type == "okPLL22150":
                        source_entry, value_entry = widget
                        kwargs[prop] = {"source": source_entry.get(), "value": int(value_entry.get())}
                    elif prop.startswith("output") and component.component_type == "okPLL22150":
                        source_entry, value_entry = widget
                        kwargs[prop] = {"source": source_entry.get(), "value": value_entry.get()}
                    elif prop in ["pll0", "pll1"] and component.component_type == "okPLL22393":
                        p_entry, q_entry = widget
                        kwargs[prop] = {"p": int(p_entry.get()), "q": int(q_entry.get())}
                    elif prop.startswith("output") and component.component_type == "okPLL22393":
                        source_entry, divider_entry, value_entry = widget
                        kwargs[prop] = {
                            "source": source_entry.get(),
                            "divider": int(divider_entry.get()),
                            "value": value_entry.get()
                        }
                    elif prop in ["p", "q"] and component.component_type == "okPLL22150":
                        kwargs[prop] = int(widget.get())
                    elif prop in ["position", "size"]:
                        parts = widget.get().split(",")
                        if len(parts) != 2:
                            raise ValueError(f"Format invalide pour {prop}. Utilisez 'x,y' ou 'width,height'.")
                        kwargs[prop] = tuple(map(int, parts))
                    elif prop == "endpoint":
                        if not is_valid_hex(widget.get()):
                            raise ValueError(f"L'endpoint doit être au format hexadécimal (ex: 0x20).")
                        kwargs[prop] = widget.get()
                    elif prop == "bit":
                        if not is_valid_bit(widget.get()):
                            raise ValueError(f"Le bit doit être un entier entre 0 et 15.")
                        kwargs[prop] = int(widget.get())
                    elif prop == "color":
                        if not is_valid_color(widget.get()):
                            raise ValueError(f"La couleur doit être au format #RRGGBB.")
                        kwargs[prop] = widget.get()
                    elif prop in ["minvalue", "maxvalue", "value", "range", "length"]:
                        if not is_valid_number(widget.get(), min_val=0):
                            raise ValueError(f"{prop} doit être un nombre entier positif.")
                        kwargs[prop] = int(widget.get())
                    elif prop == "radix":
                        radix_name = widget.get().upper()
                        radix_map = {v: k for k, v in XFPComponent.RADIX_DISPLAY_NAMES.items()}
                        kwargs[prop] = radix_map.get(radix_name, 16)
                    elif prop == "style":
                        kwargs[prop] = widget.get()
                    elif prop == "label" and component.component_type == "okLED":
                        text_entry, align_entry = widget
                        kwargs[prop] = {"text": text_entry.get(), "align": align_entry.get()}
                    elif prop in ["starttrigger", "donetrigger"]:
                        endpoint_entry, bit_entry = widget
                        kwargs[prop] = {"endpoint": endpoint_entry.get(), "bit": int(bit_entry.get())}
                    elif prop == "append":
                        kwargs[prop] = widget.get()
                    elif prop == "filename":
                        kwargs[prop] = widget.get()
                    elif prop == "tooltip":
                        kwargs[prop] = widget.get()
                    else:
                        kwargs[prop] = widget.get()
                new_component = XFPComponent(component.component_type, **kwargs)
                self.builder.update_component(index, new_component, panel_name)
                self.update_component_list()
                self.update_preview()
                dialog.destroy()
            except Exception as e:
                messagebox.showerror("Erreur", str(e))
        
        ttk.Button(frame, text="Valider", command=on_submit).pack(side=tk.RIGHT, pady=10)
        ttk.Button(frame, text="Annuler", command=dialog.destroy).pack(side=tk.LEFT, pady=10)
    
    def delete_component(self):
        selection = self.component_listbox.curselection()
        if not selection:
            messagebox.showerror("Erreur", "Veuillez sélectionner un composant à supprimer.")
            return
        index = selection[0]
        panel_name = self.current_panel_name.get()
        self.builder.delete_component(index, panel_name)
        self.update_component_list()
        self.update_preview()
    
    def add_panel_dialog(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Ajouter un Panel")
        dialog.transient(self.root)
        dialog.grab_set()
        frame = ttk.Frame(dialog, padding="10")
        frame.pack(fill=tk.BOTH, expand=True)
        ttk.Label(frame, text="Le nom du panel sera assigné automatiquement (panel1, panel2, ...).").pack(anchor=tk.W, pady=5)
        ttk.Label(frame, text="Titre:").pack(anchor=tk.W)
        title_entry = ttk.Entry(frame)
        title_entry.pack(fill=tk.X, pady=5)
        ttk.Label(frame, text="Taille (width,height):").pack(anchor=tk.W)
        size_entry = ttk.Entry(frame)
        size_entry.insert(0, "800,600")
        size_entry.pack(fill=tk.X, pady=5)
        
        def on_submit():
            try:
                title = title_entry.get()
                size_parts = size_entry.get().split(",")
                if len(size_parts) != 2:
                    raise ValueError("Format invalide pour la taille. Utilisez 'width,height'.")
                size = (int(size_parts[0]), int(size_parts[1]))
                existing_panels = list(self.builder.panels.keys())
                max_index = 0
                for panel_name in existing_panels:
                    if panel_name.startswith("panel"):
                        try:
                            index = int(panel_name[5:])
                            if index > max_index:
                                max_index = index
                        except ValueError:
                            pass
                new_panel_name = f"panel{max_index + 1}"
                self.builder.add_panel(new_panel_name, title, size)
                self.current_panel_name.set(new_panel_name)
                self.update_panel_combobox()
                self.update_component_list()
                self.update_preview()
                dialog.destroy()
            except Exception as e:
                messagebox.showerror("Erreur", str(e))
        
        ttk.Button(frame, text="Valider", command=on_submit).pack(side=tk.RIGHT, pady=10)
        ttk.Button(frame, text="Annuler", command=dialog.destroy).pack(side=tk.LEFT, pady=10)
    
    def edit_panel_dialog(self):
        panel_name = self.current_panel_name.get()
        if not panel_name or panel_name not in self.builder.panels:
            messagebox.showerror("Erreur", "Veuillez sélectionner un panel à modifier.")
            return
        dialog = tk.Toplevel(self.root)
        dialog.title(f"Modifier le Panel {panel_name}")
        dialog.transient(self.root)
        dialog.grab_set()
        frame = ttk.Frame(dialog, padding="10")
        frame.pack(fill=tk.BOTH, expand=True)
        ttk.Label(frame, text=f"Nom: {panel_name} (non modifiable)").pack(anchor=tk.W, pady=5)
        ttk.Label(frame, text="Titre:").pack(anchor=tk.W)
        title_entry = ttk.Entry(frame)
        title_entry.insert(0, self.builder.panels[panel_name]["title"])
        title_entry.pack(fill=tk.X, pady=5)
        ttk.Label(frame, text="Taille (width,height):").pack(anchor=tk.W)
        size_entry = ttk.Entry(frame)
        width, height = self.builder.panels[panel_name]["size"]
        size_entry.insert(0, f"{width},{height}")
        size_entry.pack(fill=tk.X, pady=5)
        
        def on_submit():
            try:
                title = title_entry.get()
                size_parts = size_entry.get().split(",")
                if len(size_parts) != 2:
                    raise ValueError("Format invalide pour la taille. Utilisez 'width,height'.")
                size = (int(size_parts[0]), int(size_parts[1]))
                self.builder.panels[panel_name]["title"] = title
                self.builder.panels[panel_name]["size"] = size
                self.update_preview()
                dialog.destroy()
            except Exception as e:
                messagebox.showerror("Erreur", str(e))
        
        ttk.Button(frame, text="Valider", command=on_submit).pack(side=tk.RIGHT, pady=10)
        ttk.Button(frame, text="Annuler", command=dialog.destroy).pack(side=tk.LEFT, pady=10)
    
    def delete_panel_dialog(self):
        panel_name = self.current_panel_name.get()
        if not panel_name or panel_name not in self.builder.panels:
            messagebox.showerror("Erreur", "Veuillez sélectionner un panel à supprimer.")
            return
        if len(self.builder.panels) == 1:
            messagebox.showerror("Erreur", "Vous ne pouvez pas supprimer le dernier panel.")
            return
        if messagebox.askyesno("Confirmation", f"Voulez-vous vraiment supprimer le panel '{panel_name}' ?"):
            old_panel = self.current_panel_name.get()
            self.builder.delete_panel(panel_name)
            remaining_panels = list(self.builder.panels.keys())
            if remaining_panels:
                if old_panel == panel_name:
                    self.current_panel_name.set(remaining_panels[0])
                    self.builder.current_panel = remaining_panels[0]
                else:
                    self.current_panel_name.set(old_panel)
            self.renumber_panels()
            self.update_panel_combobox()
            self.update_component_list()
            self.update_preview()
    
    def renumber_panels(self):
        existing_panels = sorted(self.builder.panels.keys(), key=lambda x: int(x[5:]) if x.startswith("panel") else 0)
        new_names = {}
        for i, panel_name in enumerate(existing_panels, start=1):
            new_name = f"panel{i}"
            if panel_name != new_name:
                new_names[panel_name] = new_name
        for old_name, new_name in new_names.items():
            panel_data = self.builder.panels[old_name]
            del self.builder.panels[old_name]
            self.builder.panels[new_name] = panel_data
            if self.current_panel_name.get() == old_name:
                self.current_panel_name.set(new_name)
                self.builder.current_panel = new_name
        self.update_panel_combobox()
    
    def reorder_panels_dialog(self):
        if len(self.builder.panels) <= 1:
            messagebox.showinfo("Information", "Il faut au moins 2 panels pour les réorganiser.")
            return
        dialog = tk.Toplevel(self.root)
        dialog.title("Réorganiser les Panels")
        dialog.transient(self.root)
        dialog.grab_set()
        frame = ttk.Frame(dialog, padding="10")
        frame.pack(fill=tk.BOTH, expand=True)
        ttk.Label(frame, text="Ordre des panels:").pack(anchor=tk.W, pady=5)
        panel_listbox = tk.Listbox(frame, selectmode=tk.EXTENDED)
        panel_listbox.pack(fill=tk.BOTH, expand=True, pady=5)
        for panel_name in sorted(self.builder.panels.keys(), key=lambda x: int(x[5:]) if x.startswith("panel") else 0):
            panel_listbox.insert(tk.END, panel_name)
        button_frame = ttk.Frame(frame)
        button_frame.pack(fill=tk.X, pady=5)
        
        def move_up():
            selection = panel_listbox.curselection()
            if not selection:
                return
            index = selection[0]
            if index > 0:
                panel_listbox.insert(index - 1, panel_listbox.get(index))
                panel_listbox.delete(index + 1)
                panel_listbox.selection_set(index - 1)
        
        def move_down():
            selection = panel_listbox.curselection()
            if not selection:
                return
            index = selection[0]
            if index < panel_listbox.size() - 1:
                panel_listbox.insert(index + 2, panel_listbox.get(index))
                panel_listbox.delete(index)
                panel_listbox.selection_set(index + 1)
        
        ttk.Button(button_frame, text="Monter", command=move_up).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="Descendre", command=move_down).pack(side=tk.LEFT, padx=5)
        
        def on_submit():
            new_order = [panel_listbox.get(i) for i in range(panel_listbox.size())]
            self.builder.reorder_panels(new_order)
            self.update_panel_combobox()
            self.update_component_list()
            self.update_preview()
            dialog.destroy()
        
        ttk.Button(frame, text="Valider", command=on_submit).pack(side=tk.RIGHT, pady=10)
        ttk.Button(frame, text="Annuler", command=dialog.destroy).pack(side=tk.LEFT, pady=10)
    
    def update_panel_combobox(self):
        panel_names = sorted(self.builder.panels.keys(), key=lambda x: int(x[5:]) if x.startswith("panel") else 0)
        self.panel_combobox["values"] = panel_names
        if panel_names:
            self.panel_combobox.set(self.current_panel_name.get())
    
    def update_component_list(self):
        panel_name = self.current_panel_name.get()
        if panel_name not in self.builder.panels:
            self.component_listbox.delete(0, tk.END)
            return
        self.component_listbox.delete(0, tk.END)
        for component in self.builder.panels[panel_name]["components"]:
            label = component.properties.get("label", {}) if isinstance(component.properties.get("label", ""), dict) else component.properties.get("label", component.properties.get("endpoint", "N/A"))
            if isinstance(label, dict):
                label = label.get("text", "")
            self.component_listbox.insert(tk.END, f"{component.component_type} - {label}")

                    
    
    def update_preview(self):
        self.preview_canvas.delete("all")
        panel_name = self.current_panel_name.get()
        if panel_name not in self.builder.panels:
            return
        panel_data = self.builder.panels[panel_name]
        width, height = panel_data["size"]
        self.preview_canvas.config(width=width, height=height)
        self.preview_canvas.create_rectangle(
            0, 0, width, height,
            outline="red", width=2, tags=("panel_frame",)
        )
        for component in panel_data["components"]:
            self.draw_component(component)
    
    def draw_component(self, component: XFPComponent):
        props = component.properties
        color = XFPComponent.COMPONENT_COLORS.get(component.component_type, "lightgray")
        
        # Dessiner un cadre pointillé autour du composant si il a un label ou une taille définie
        if "position" in props and "size" in props:
            x, y = props["position"]
            width, height = props["size"]
            self.preview_canvas.create_rectangle(
                x, y, x + width, y + height,
                outline="black", dash=(3, 3), tags=("component",)
            )
        
        if component.component_type == "okPushbutton":
            x, y = props["position"]
            width, height = props["size"]
            self.preview_canvas.create_rectangle(x, y, x + width, y + height, outline="black", fill=color, tags=("component",))
            self.preview_canvas.create_text(x + width // 2, y + height // 2, text=props.get("label", ""), tags=("component",))
        
        elif component.component_type == "okLED":
            x, y = props["position"]
            width, height = props["size"]
            led_color = props.get("color", "#00ff00")
            style = props.get("style", "SQUARE")
            label = props.get("label", {})
            
            # Pour les LEDs, height est la taille de la LED (carré ou rond)
            led_size = height
            
            if style == "ROUND":
                self.preview_canvas.create_oval(x, y, x + led_size, y + led_size, outline="black", fill=led_color, tags=("component",))
            else:
                self.preview_canvas.create_rectangle(x, y, x + led_size, y + led_size, outline="black", fill=led_color, tags=("component",))
            
            # Afficher le label selon l'alignement
            if isinstance(label, dict) and label.get("text", ""):
                align = label.get("align", "bottom")
                if align == "left":
                    self.preview_canvas.create_text(x - 5, y + led_size // 2, text=label["text"], anchor=tk.E, tags=("component",))
                elif align == "right":
                    self.preview_canvas.create_text(x + led_size + 5, y + led_size // 2, text=label["text"], anchor=tk.W, tags=("component",))
                elif align == "top":
                    self.preview_canvas.create_text(x + led_size // 2, y - 5, text=label["text"], anchor=tk.S, tags=("component",))
                else:  # bottom
                    self.preview_canvas.create_text(x + led_size // 2, y + led_size + 5, text=label["text"], anchor=tk.N, tags=("component",))
        
        elif component.component_type == "okStaticText":
            x, y = props["position"]
            width, height = props.get("size", (60, 20))
            self.preview_canvas.create_text(x, y, text=props.get("label", ""), anchor=tk.NW, tags=("component",))
        
        elif component.component_type == "okStaticBox":
            x, y = props["position"]
            width, height = props["size"]
            self.preview_canvas.create_rectangle(x, y, x + width, y + height, outline="black", dash=(3, 3), tags=("component",))
            self.preview_canvas.create_text(x + 5, y + 5, text=props.get("label", ""), anchor=tk.NW, tags=("component",))
        
        elif component.component_type == "okToggleButton":
            x, y = props["position"]
            width, height = props.get("size", (20, 20))
            self.preview_canvas.create_rectangle(x, y, x + width, y + height, outline="black", fill=color, tags=("component",))
            self.preview_canvas.create_text(x + width // 2, y + height // 2, text=props.get("label", ""), tags=("component",))
        
        elif component.component_type == "okDigitDisplay":
            x, y = props["position"]
            width, height = props["size"]
            self.preview_canvas.create_text(x + width // 2, y + height // 2, text="0", tags=("component",))
        
        elif component.component_type == "okHex":
            x, y = props["position"]
            width, height = props["size"]
            self.preview_canvas.create_text(x + width // 2, y + height // 2, text="0x00", tags=("component",))
        
        elif component.component_type == "okSlider":
            x, y = props["position"]
            width, height = props["size"]
            self.preview_canvas.create_text(x + width // 2, y + height // 2, text=props.get("label", ""), tags=("component",))
        
        elif component.component_type == "okGauge":
            x, y = props["position"]
            width, height = props["size"]
            self.preview_canvas.create_text(x + width // 2, y + height // 2, text=props.get("label", ""), tags=("component",))
        
        elif component.component_type == "okToggleCheck":
            x, y = props["position"]
            width, height = props.get("size", (100, 20))
            self.preview_canvas.create_rectangle(x, y, x + 20, y + 20, outline="black", fill=color, tags=("component",))
            self.preview_canvas.create_text(x + 25, y + 10, text=props.get("label", ""), anchor=tk.W, tags=("component",))
        
        elif component.component_type == "okCombobox":
            x, y = props["position"]
            width, height = props["size"]
            self.preview_canvas.create_text(x + width // 2, y + height // 2, text=props.get("label", "Combo"), tags=("component",))
        
        elif component.component_type == "okDigitEntry":
            x, y = props["position"]
            width, height = props["size"]
            self.preview_canvas.create_text(x + width // 2, y + height // 2, text=props.get("label", ""), tags=("component",))
        
        elif component.component_type == "okTriggerButton":
            x, y = props["position"]
            width, height = props["size"]
            self.preview_canvas.create_text(x + width // 2, y + height // 2, text=props.get("label", ""), tags=("component",))
        
        elif component.component_type == "okTriggerLog":
            x, y = props["position"]
            width, height = props["size"]
            self.preview_canvas.create_text(x + width // 2, y + height // 2, text="Trigger Log", tags=("component",))
        
        elif component.component_type == "okTriggerMessage":
            x, y = props["position"]
            width, height = props["size"]
            self.preview_canvas.create_text(x + width // 2, y + height // 2, text=props.get("label", ""), tags=("component",))
        
        elif component.component_type == "okTriggerSound":
            x, y = props["position"]
            width, height = props.get("size", (200, 100))
            self.preview_canvas.create_text(x + width // 2, y + height // 2, text=props.get("label", ""), tags=("component",))
        
        elif component.component_type == "okPLL22150":
            x, y = props["position"]
            width, height = props["size"]
            self.preview_canvas.create_text(x + width // 2, y + height // 2, text=props.get("label", "PLL22150"), tags=("component",))
        
        elif component.component_type == "okPLL22393":
            x, y = props["position"]
            width, height = props["size"]
            self.preview_canvas.create_text(x + width // 2, y + height // 2, text=props.get("label", "PLL22393"), tags=("component",))
        
        elif component.component_type == "okFilePipe":
            x, y = props["position"]
            width, height = props["size"]
            self.preview_canvas.create_text(x + width // 2, y + height // 2, text=props.get("label", "FilePipe"), tags=("component",))
        
        elif component.component_type == "okKeyPanel":
            x, y = props["position"]
            width, height = props["size"]
            color = props.get("color", "#b0f0b0")
            self.preview_canvas.create_rectangle(x, y, x + width, y + height, outline="black", fill=color, tags=("component",))
            self.preview_canvas.create_text(x + width // 2, y + height // 2, text=props.get("label", "KeyPanel"), tags=("component",))
    
    def undo(self):
        if self.builder.undo():
            self.update_component_list()
            self.update_preview()
            self.update_panel_combobox()
    
    def redo(self):
        if self.builder.redo():
            self.update_component_list()
            self.update_preview()
            self.update_panel_combobox()
    
    def open_xfp(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Fichiers XFP", "*.xfp"), ("Fichiers XML", "*.xml")],
            title="Ouvrir un fichier XFP"
        )
        if file_path:
            if self.builder.import_from_file(file_path):
                panel_names = sorted(self.builder.panels.keys(), key=lambda x: int(x[5:]) if x.startswith("panel") else 0)
                if panel_names:
                    self.current_panel_name.set(panel_names[0])
                    self.builder.current_panel = panel_names[0]
                    self.update_panel_combobox()
                    self.update_component_list()
                    self.update_preview()
                messagebox.showinfo("Succès", f"Fichier XFP chargé avec succès: {file_path}")
            else:
                messagebox.showerror("Erreur", f"Impossible de charger le fichier: {file_path}")
    
    def export_xfp(self):
        file_path = filedialog.asksaveasfilename(
            defaultextension=".xfp",
            filetypes=[("Fichiers XFP", "*.xfp"), ("Fichiers XML", "*.xml")],
            title="Enregistrer le fichier XFP"
        )
        if file_path:
            try:
                self.builder.export_to_file(file_path)
                messagebox.showinfo("Succès", f"Fichier XFP enregistré avec succès: {file_path}")
            except Exception as e:
                messagebox.showerror("Erreur", f"Impossible d'enregistrer le fichier: {e}")

#---------------------Exemples/Function principale--------------------#
if __name__ == "__main__":
    root = tk.Tk()
    app = XFPGUI(root)
    root.mainloop()