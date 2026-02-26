from command import Command

class HelpCommand(Command):
    def execute(self, args):
        print("Available commands: help, design, simulate, exit")
