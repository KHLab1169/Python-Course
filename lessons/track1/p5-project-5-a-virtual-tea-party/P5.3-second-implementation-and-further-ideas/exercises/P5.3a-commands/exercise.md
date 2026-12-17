# Commands

Support /who to list users, /nick to change name and /quit to leave.

`/nick` refuses a name that someone else is using. A command that doesn't exist gets a help line, and nobody else sees it.

## Hints

- A line that starts with / is a command, not a message. Strip the slash and split it with partition(' ') into the command name and its argument.
- Write one method per command, do_who, do_nick and do_quit, and find the right one with getattr(self, 'do_' + command, None). Reply with a help line when it does not exist.
- Have each command method return True to keep the user connected and False to end their loop, so /quit just returns False. /nick should refuse names already in use.

## Explanation

A small User class holds the writer and the name together, so /nick only changes one attribute and every later message uses the new name. Adding a command is just adding a do_ method. Returning False from do_quit and breaking out of the loop lets the finally block do the usual clean-up, so /quit and closing the window behave the same.

## Checklist

- Support /who to list users, /nick to change name and /quit to leave
- /who, /nick and /quit work, and an unknown command gets a help line
- After /nick, later messages show the new name
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
