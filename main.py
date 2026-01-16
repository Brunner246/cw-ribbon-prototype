import sys
import os

sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from PyQt6.QtWidgets import QApplication
from src.core.manager import PluginManager
from src.core.plugin import Plugin
from src.ui.main_window import MainWindow

# --- Define Mock Plugins ---

class IfcExportPlugin(Plugin):
    @property
    def metadata(self):
        return {
            "id": "com.example.ifcExport",
            "displayName": "Export IFC",
            "icon": None,
            "category": { "tab": "Export", "panel": "Exchange", "subsection": "BIM", "order": 1 },
            "shortcut": "Ctrl+E",
            "description": "Export model to IFC format"
        }

class BcfExportPlugin(Plugin):
    @property
    def metadata(self):
        return {
            "id": "com.example.bcfExport",
            "displayName": "Export BCF",
            "icon": None,
            "category": { "tab": "Export", "panel": "Exchange", "subsection": "BIM", "order": 2 },
            "description": "Export issues to BCF"
        }

class WallBuilderPlugin(Plugin):
    @property
    def metadata(self):
        return {
            "id": "com.example.wallBuilder",
            "displayName": "Draw Wall",
            "category": { "tab": "Home", "panel": "Build", "order": 1 },
            "shortcut": "W"
        }

class DoorBuilderPlugin(Plugin):
    @property
    def metadata(self):
        return {
            "id": "com.example.doorBuilder",
            "displayName": "Draw Door",
            "category": { "tab": "Home", "panel": "Build", "order": 12 }, 
        }

class WindowBuilderPlugin(Plugin):
    @property
    def metadata(self):
        return {
            "id": "com.example.windowBuilder",
            "displayName": "Draw Window",
            "category": { "tab": "Home", "panel": "Build", "order": 13 },
        }

class RoofBuilderPlugin(Plugin):
    @property
    def metadata(self):
        return {
            "id": "com.example.roofBuilder",
            "displayName": "Draw Roof",
            "category": { "tab": "Home", "panel": "Build", "order": 14 },
        }

class AnalysisPlugin(Plugin):
    @property
    def metadata(self):
        return {
            "id": "com.example.analysis",
            "displayName": "Structural Analysis",
            "category": { "tab": "Plugins", "panel": "Analysis", "order": 5 },
        }

class RhinoExportPlugin(Plugin):
    @property
    def metadata(self):
        return {
            "id": "com.example.rhinoExport",
            "displayName": "Export my Beam to 3dm",
            "category": { "tab": "Export", "panel": "Geometry", "order": 1 },
            "description": "Export beam to Rhino 3dm"
        }

# Developer Tool
class DebugConsolePlugin(Plugin):
    @property
    def metadata(self):
        return {
            "id": "com.example.debug",
            "displayName": "Debug Console",
            "category": { "tab": "Developer", "panel": "Tools", "order": 1 }
        }

# Missing Metadata (Fallback test)
class LegacyPlugin(Plugin):
    @property
    def metadata(self):
        return {
            "id": "legacy.tool",
            "displayName": "Old Tool"
            # No category -> Should go to Plugins -> Other
        }

def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion") 
    
    manager = PluginManager()
    
    # Register Plugins
    manager.register_plugin(IfcExportPlugin())
    manager.register_plugin(BcfExportPlugin())
    manager.register_plugin(WallBuilderPlugin())
    manager.register_plugin(DoorBuilderPlugin())
    manager.register_plugin(WindowBuilderPlugin())
    manager.register_plugin(RoofBuilderPlugin())
    manager.register_plugin(AnalysisPlugin())
    manager.register_plugin(RhinoExportPlugin())
    manager.register_plugin(DebugConsolePlugin())
    manager.register_plugin(LegacyPlugin())
    
    window = MainWindow(manager)
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
