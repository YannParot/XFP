# -*- coding: utf-8 -*-
"""
Created on Wed Jun 10 11:33:11 2026

##test simple

@author: Yann PAROT
"""

#---------------third party import----------------#

import xml.etree.ElementTree as ET

from core.xfp_builder import XFPBuilder

from models.key_item import KeyEventType


#test du builder#
xfp_object = XFPBuilder()

#import
#warnings = xfp_object.import_from_xfp("C:\\Users\\Yann PAROT\\00 - Travail\\00 - PROJETS\\05 - ATHENA\\04-Electronique\\03-EGSE\\08 - XML Opal Kelly\\DCDC_Controller.xfp")
#export
#xfp_object.export_to_xfp("C:\\Users\\Yann PAROT\\00 - Travail\\00 - PROJETS\\05 - ATHENA\\04-Electronique\\03-EGSE\\08 - XML Opal Kelly\\test.xfp")

# new_component = xfp_object.create_component(0,"okKeyPanel")
# new_component.add_key(KeyEventType.PRESS,"KEY_UP","0x20",0)
# new_component.add_key(KeyEventType.TOGGLE,"KEY_END","0x21",0)
# new_component.add_key(KeyEventType.TRIGGER,"KEY_DOWN","0x22",0)
# new_component.add_key(KeyEventType.TRIGGER,"KEY_RIGHT","0x20",0,uptag = True)

new_component = xfp_object.create_component(0,"okTriggerButton") #corriger le comportement non liste!

new_component = xfp_object.create_component(0,"okTriggerLog")

new_component = xfp_object.create_component(0,"okTriggerMessage")
new_component.add_trigger(endpoint="0x20",bit=0,message="Trigger1",delay = None,background = None,foreground = None)
new_component.add_trigger(endpoint="0x20",bit=1,message="Trigger2",delay = 0.5,background = None,foreground = None)
new_component.add_trigger(endpoint="0x20",bit=2,message="Trigger3",delay = None,background = "0xFF0000",foreground = None)
new_component.add_trigger(endpoint="0x20",bit=3,message="Trigger4",delay = None,background = None,foreground = "0xFF0000")
new_component.add_trigger(endpoint="0x20",bit=0,message="All options",delay = 0.5,background = "0xFF0000",foreground = "0x00FF00")

new_component = xfp_object.create_component(0,"okTriggerSound")

#check console
tree_root_element = xfp_object.get_xfp_root()
ET.indent(tree_root_element, space="   ")
print(ET.tostring(tree_root_element, encoding="unicode"))



