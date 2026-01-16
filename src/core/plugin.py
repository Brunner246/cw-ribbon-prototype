from dataclasses import dataclass
from typing import Optional, Dict, Any
from PyQt6.QtGui import QAction
from PyQt6.QtWidgets import QWidget

@dataclass
class PluginMetadata:
    id: str
    display_name: str
    icon: Optional[str] # Path or resource name
    category_tab: str
    category_panel: str
    category_subsection: Optional[str] # Supports one level of submenu
    category_order: int
    shortcut: Optional[str] = None
    description: str = ""

class Plugin:
    def __init__(self):
        self._action: Optional[QAction] = None

    @property
    def metadata(self) -> Dict[str, Any]:
        """
        Returns the raw metadata dictionary.
        """
        raise NotImplementedError

    def create_action(self, parent: QWidget) -> QAction:
        """
        Creates and returns the QAction for this plugin.
        """
        if not self._action:
            meta = self.metadata
            self._action = QAction(meta.get("displayName", "Unknown"), parent)
            if meta.get("shortcut"):
                self._action.setShortcut(meta["shortcut"])
            self._action.triggered.connect(self.on_trigger)
            # Note: In a real app, icon loading logic would go here
        return self._action

    def on_trigger(self):
        print(f"Plugin triggered: {self.metadata.get('displayName')} (ID: {self.metadata.get('id')})")

    def get_parsed_metadata(self) -> PluginMetadata:
        data = self.metadata
        cat = data.get("category", {})
        return PluginMetadata(
            id=data.get("id", "unknown"),
            display_name=data.get("displayName", "Unknown"),
            icon=data.get("icon"),
            category_tab=cat.get("tab", "Plugins"),
            category_panel=cat.get("panel", "Other"),
            category_subsection=cat.get("subsection"),
            category_order=cat.get("order", 999),
            shortcut=data.get("shortcut"),
            description=data.get("description", "")
        )
