import re

text = """Contact ada@example.com for the schedule, or
grace.hopper@navy.mil.us if it is urgent. Ignore the @ sign
in "meet @ noon" and write to linus+lists@kernel.org."""
# Use re.findall to print every email address
