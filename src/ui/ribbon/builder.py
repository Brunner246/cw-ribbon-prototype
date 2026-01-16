from typing import TYPE_CHECKING, Dict, List
from PyQt6.QtWidgets import QMenu
from .widget import RibbonWidget

if TYPE_CHECKING:
    from ...core.manager import PluginManager

# Feature Flag
SHOW_DEVELOPER_TAB = False

class RibbonBuilder:
    def __init__(self, plugin_manager: 'PluginManager', ribbon_widget: RibbonWidget):
        self.manager = plugin_manager
        self.ribbon = ribbon_widget
        
    def build(self):
        plugins = self.manager.get_all_plugins()
        
        # Structure: Tab -> Panel -> List[Plugin]
        structure = {} 
        favorites = []
        
        # Hardcoded Favorites IDs
        FAV_IDS = ["com.example.ifcExport", "com.example.wallBuilder"] 
        
        for p in plugins:
            meta = p.get_parsed_metadata()
            
            # 1. Developer Tab Toggle
            if meta.category_tab == "Developer" and not SHOW_DEVELOPER_TAB:
                continue
                
            # 2. Collect Favorites
            if meta.id in FAV_IDS:
                favorites.append(p)
                
            # 3. Fallback Rules
            tab = meta.category_tab or "Plugins"
            panel = meta.category_panel or "Other"
            
            if tab not in structure:
                structure[tab] = {}
            if panel not in structure[tab]:
                structure[tab][panel] = []
                
            structure[tab][panel].append(p)
            
        # 4. Define Tab Order
        ORDERED_TABS = ["Home", "Export", "Plugins", "Developer"]
        
        all_tabs = list(structure.keys())
        if favorites and "Home" not in all_tabs:
            all_tabs.append("Home")
            
        sorted_tabs = sorted(all_tabs, key=lambda t: ORDERED_TABS.index(t) if t in ORDERED_TABS else 99)
        
        for tab_name in sorted_tabs:
            # Create a Menu Button for each Tab
            menu = self.ribbon.add_menu_button(tab_name)
            
            # Special Case: Favorites Section on Home
            if tab_name == "Home" and favorites:
                self._add_section_header(menu, "Favorites")
                for fav_p in favorites:
                    menu.addAction(fav_p.create_action(self.ribbon))
                menu.addSeparator()
            
            if tab_name not in structure:
                continue
                
            panels_dict = structure[tab_name]
            
            # Sort Panels
            for panel_name in sorted(panels_dict.keys()):
                panel_plugins = panels_dict[panel_name]
                panel_plugins.sort(key=lambda x: (x.get_parsed_metadata().category_order, x.get_parsed_metadata().display_name))
                
                # Add a Header/Separator for the Panel
                self._add_section_header(menu, panel_name)
                
                # Track created submenus within this panel
                submenus: Dict[str, QMenu] = {}
                
                for p in panel_plugins:
                    meta = p.get_parsed_metadata()
                    
                    if meta.category_subsection:
                        # Add to Submenu
                        sub_name = meta.category_subsection
                        if sub_name not in submenus:
                            submenus[sub_name] = menu.addMenu(sub_name)
                        
                        submenus[sub_name].addAction(p.create_action(self.ribbon))
                    else:
                        # Add directly to Panel section
                        menu.addAction(p.create_action(self.ribbon))
                    
    def _add_section_header(self, menu: QMenu, title: str):
        """Adds a labeled separator/section header to the menu."""
        menu.addSection(title)
