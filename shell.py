import cmd
from command import CommandRegistry
from plugin_manager import PluginManager

class EDAShell(cmd.Cmd):
    intro = "Welcome to EDA Tool Shell. Type 'help' for commands."
    prompt = "eda> "

    def __init__(self, config):
        super().__init__()
        self.config = config
        self.registry = CommandRegistry()
        self.plugins = PluginManager(self.registry)
        self.plugins.load_all()

    def default(self, line):
        parts = line.strip().split()
        if not parts:
            return
        cmd_name = parts[0]
        args = parts[1:]
        command = self.registry.get(cmd_name)
        if command:
            try:
                command.execute(args)
            except Exception as e:
                print(f"Error: {e}")
        else:
            print(f"Unknown command: {cmd_name}")

    def do_exit(self, arg):
        print("Exiting EDA Shell.")
        return True
