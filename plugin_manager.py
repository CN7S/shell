import importlib
import os

class PluginManager:
    def __init__(self, registry):
        self.registry = registry
        self.plugins = []

    def load_all(self, plugin_dir="plugins"):
        for fname in os.listdir(plugin_dir):
            if fname.endswith(".py") and not fname.startswith("_"):
                mod_name = fname[:-3]
                mod = importlib.import_module(f"{plugin_dir}.{mod_name}")
                if hasattr(mod, "register"):
                    mod.register(self.registry)
                    self.plugins.append(mod_name)
