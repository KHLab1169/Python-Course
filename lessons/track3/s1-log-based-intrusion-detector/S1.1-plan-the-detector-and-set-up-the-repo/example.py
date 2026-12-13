import re

# Named groups make the pattern self-documenting and the result easy to use
FAILED = re.compile(
    r"Failed (?P<method>\S+) for (?:invalid user )?(?P<user>\S+) "
    r"from (?P<ip>[0-9a-fA-F.:]+) port (?P<port>\d+)"
)

lines = [
    "Nov  3 21:14:01 web1 sshd[2101]: Failed password for invalid user admin from 203.0.113.7 port 51522 ssh2",
    "Nov  3 21:14:07 web1 sshd[2104]: Failed password for root from 203.0.113.7 port 51544 ssh2",
    "Nov  3 21:20:11 web1 sshd[2301]: Accepted publickey for noor from 192.0.2.10 port 50022 ssh2",
]

for line in lines:
    match = FAILED.search(line)
    if match:
        print(match.groupdict())
    else:
        print("no match:", line[:40], "...")