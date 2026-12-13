from cmd import Cmd

class Shell(Cmd):
    prompt = "> "

    def do_greet(self, arg):
        """greet NAME: say hello to NAME"""
        print(f"Hello, {arg or 'there'}!")

    def do_exit(self, arg):
        """exit: leave the shell"""
        return True              # returning True ends cmdloop()

shell = Shell()
shell.onecmd("greet Noor")        # onecmd runs one line, as if it were typed
shell.onecmd("greet")
shell.onecmd("dance")
print(shell.onecmd("exit"))
