from typing import List
from .plugin import Plugin

class PluginManager:
    def __init__(self):
        self.plugins: List[Plugin] = []

    def register_plugin(self, plugin: Plugin):
        self.plugins.append(plugin)

    def get_all_plugins(self) -> List[Plugin]:
        return self.plugins
