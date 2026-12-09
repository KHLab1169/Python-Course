from cmd import Cmd

class Client(Cmd):
    prompt = "peer> "

    def __init__(self):
        super().__init__()
        self.files = ["recipe.txt", "map.png"]

    def do_list(self, arg):
        """list: show the files you have"""
        print(", ".join(self.files))

    def do_fetch(self, arg):
        """fetch NAME: get a file from the network"""
        if not arg:
            print("Usage: fetch NAME")
        else:
            self.files.append(arg)
            print(f"fetched {arg}")

    def do_exit(self, arg):
        """exit: leave the program"""
        return True

shell = Client()
for line in ["list", "fetch", "fetch song.mp3", "list", "dance", "help fetch", "exit"]:
    print(shell.prompt + line)
    if shell.onecmd(line):
        break