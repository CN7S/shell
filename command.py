class Command:
    def execute(self, args):
        raise NotImplementedError

class CommandRegistry:
    def __init__(self):
        self.commands = {}

    def register(self, name, command: Command):
        self.commands[name] = command

    def get(self, name):
        return self.commands.get(name)
