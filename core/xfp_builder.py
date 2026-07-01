#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
Module name: xfp_builder.py
Description: classe gérant les objets xfp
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
from core.factory import ComponentFactory
import components
from core.xml_serializer import XMLSerializer

# =============================================================================
# CLASSE POUR GÉRER LES Composants ET L'EXPORT/IMPORT XML
# =============================================================================

class XFPBuilder:
    """Classe pour gérer la création, l'export et l'import des fichiers XFP."""
    
    def __init__(self):
        self.panels = []
        self.clear()
    
    def _create_default_panel(self, **kwargs):
    
        panel = ComponentFactory.create("okPanel")
    
        panel["title"] = kwargs.pop("title", panel.name)
    
        panel["size"] = kwargs.pop("size",(800, 800))
    
        return panel
        
    #Gestion des panels
    
    def renumber_panels(self):
        for i,panel in enumerate(self.panels):
            panel.xml_name = f"panel{i+1}"
            
    def add_panel(self):
        self.panels.append(self._create_default_panel())
        self.renumber_panels()
        
    def remove_panel(self,index):
        if len(self.panels) <= 1:
            raise ValueError(
            "Impossible de supprimer le dernier panel."
        )
        del self.panels[index]
        self.renumber_panels()
    
    def get_panel(self,index):      
        return self.panels[index]
    
    def _clear_all(self):
        self.panels.clear()    
    
    def clear(self):
        self._clear_all()
        self.panels.append(self._create_default_panel(title="Main Panel"))
        self.renumber_panels()
    
    
    #Gestion composants
    def create_component(self,panel_index,component_type,**kwargs):
    
        component = ComponentFactory.create(component_type,**kwargs)
    
        self.panels[panel_index].add_child(component)
    
        return component
    
    def delete_component(self, panel_index,component_index):
        
        panel = self.panel[panel_index]
        
        del panel.children[component_index]
        
    def add_component(self,panel_index,component):
        
        self.panels[panel_index].add_child(component)
        
    def get_component(self,panel_index,component_index):
        
        return self.panel[panel_index].children[component_index]
    
    #Gestion XML    
    
    def get_xfp_root(self):
        root = ET.Element("resource", {"version": "2.3.0.1"})
        for panel in self.panels:
            root.append(panel.to_xml())
        return root
        
    def export_to_xfp(self,file_path):
        tree = ET.ElementTree(self.get_xfp_root())
        ET.indent(tree, space="   ")
        tree.write(file_path,encoding="iso-8859-1",xml_declaration=True)
    
    def import_from_xfp(self,file_path):  
        self._clear_all()
        warnings = []
        tree = ET.parse(file_path)
        root = tree.getroot()
        
        for element in root:

            if (element.tag == "object"
                and
                element.attrib.get("class") == "okPanel"
                ):
                try:        
                    panel = XMLSerializer.deserialize_tree(element,warnings) 
                except ValueError as e:
                    warnings.append(str(e))
                    continue
                
                self.panels.append(panel)
                    
        self.renumber_panels()
        
        return warnings
        
        
        