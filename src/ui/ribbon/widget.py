from PyQt6.QtWidgets import QFrame, QHBoxLayout, QToolButton, QMenu, QSizePolicy
from PyQt6.QtCore import Qt, QSize

class RibbonWidget(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setFixedHeight(40) # A compact bar height
        
        # Styling
        self.setStyleSheet("""
            RibbonWidget { 
                background-color: #f0f0f0; 
                border-bottom: 1px solid #c0c0c0; 
            }
            QToolButton {
                border: none;
                border-radius: 2px;
                padding: 5px 10px;
                font-size: 12px;
                color: #333;
                background: transparent;
            }
            QToolButton:hover {
                background-color: #e0e0e0;
            }
            QToolButton:pressed, QToolButton::menu-button:pressed {
                background-color: #d0d0d0;
            }
            QToolButton::menu-indicator { 
                image: none; 
            }
        """)
        
        self._layout = QHBoxLayout(self)
        self._layout.setContentsMargins(5, 0, 5, 0)
        self._layout.setSpacing(10)
        self._layout.setAlignment(Qt.AlignmentFlag.AlignLeft)
        
    def add_menu_button(self, title: str) -> QMenu:
        """
        Adds a dropdown button with the given title and returns the associated QMenu.
        """
        btn = QToolButton(self)
        btn.setText(title)
        btn.setPopupMode(QToolButton.ToolButtonPopupMode.InstantPopup)
        btn.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextOnly) # Text only for top bar
        
        menu = QMenu(btn)
        # Style the menu to look decent
        menu.setStyleSheet("""
            QMenu {
                background-color: #ffffff;
                border: 1px solid #d0d0d0;
                color: #333333;
            }
            QMenu::item {
                padding: 6px 24px 6px 10px; /* Right padding for shortcut/arrow */
                color: #333333;
            }
            QMenu::item:selected {
                background-color: #e6e6e6;
                color: #000000;
            }
            QMenu::separator {
                height: 1px;
                background: #e0e0e0;
                margin: 4px 0px;
            }
        """)
        btn.setMenu(menu)
        
        self._layout.addWidget(btn)
        return menu
