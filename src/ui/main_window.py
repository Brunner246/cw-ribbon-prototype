from PyQt6.QtWidgets import QMainWindow, QLabel, QVBoxLayout, QWidget
from PyQt6.QtCore import Qt
from .ribbon.widget import RibbonWidget
from .ribbon.builder import RibbonBuilder

class MainWindow(QMainWindow):
    def __init__(self, plugin_manager):
        super().__init__()
        self.setWindowTitle("CAD Ribbon Prototype")
        self.resize(1000, 700)
        
        self.plugin_manager = plugin_manager
        
        # 1. Main Layout Setup
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Use VBox to stack Ribbon on top of Content
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # 2. Ribbon Widget
        self.ribbon = RibbonWidget()
        main_layout.addWidget(self.ribbon)
        
        # 3. 3D View Placeholder
        view_placeholder = QLabel("3D View Placeholder\n(Central Widget)")
        view_placeholder.setAlignment(Qt.AlignmentFlag.AlignCenter)
        view_placeholder.setStyleSheet("background-color: #2b2b2b; color: #a0a0a0; font-size: 20px; font-weight: bold;")
        main_layout.addWidget(view_placeholder, 1) # Stretch factor 1 to take remaining space
        
        # 4. Ribbon Content
        self.builder = RibbonBuilder(plugin_manager, self.ribbon)
        self.builder.build()
        
        # 5. Traditional Menu Bar (Backward Compatibility)
        self._setup_menubar()
        
    def _setup_menubar(self):
        menubar = self.menuBar()
        
        # File Menu (Static)
        file_menu = menubar.addMenu("File")
        file_menu.addAction("New")
        file_menu.addAction("Exit")
        
        # Plugins Menu (Dynamic traversal of all plugins)
        # We group them exactly as they appear in tabs for consistency
        plugins_root_menu = menubar.addMenu("Plugins")
        
        all_plugins = self.plugin_manager.get_all_plugins()
        
        # Group by Tab
        tabs = {}
        for p in all_plugins:
            meta = p.get_parsed_metadata()
            t_name = meta.category_tab or "Other"
            if t_name not in tabs:
                tabs[t_name] = []
            tabs[t_name].append(p)
            
        for tab_name, p_list in tabs.items():
            # Create Submenu for each Tab
            tab_menu = plugins_root_menu.addMenu(tab_name)
            
            for p in p_list:
                # Reuse the SAME QAction instance used in the Ribbon
                # This ensures shortcuts and signals work identically
                action = p.create_action(self)
                tab_menu.addAction(action)
