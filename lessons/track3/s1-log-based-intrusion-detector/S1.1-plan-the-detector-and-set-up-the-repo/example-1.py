import re

PATTERNS = {
    "failed": re.compile(r"Failed password for (?:invalid user )?(?P<user>\S+) from (?P<ip>[\d.]+) port \d+"),
    "accepted": re.compile(r"Accepted (?:password|publickey) for (?P<user>\S+) from (?P<ip>[\d.]+) port \d+"),
    "invalid_user": re.compile(r"Invalid user (?P<user>\S+) from (?P<ip>[\d.]+)"),
}

sample = """Nov 20 09:14:01 web1 sshd[811]: Invalid user admin from 203.0.113.9 port 50122
Nov 20 09:14:02 web1 sshd[811]: Failed password for invalid user admin from 203.0.113.9 port 50122 ssh2
Nov 20 09:14:05 web1 sshd[812]: Failed password for root from 203.0.113.9 port 50130 ssh2
Nov 20 09:20:44 web1 sshd[901]: Accepted publickey for noor from 198.51.100.4 port 61001 ssh2
Nov 20 09:21:00 web1 CRON[950]: (root) CMD (run-parts /etc/cron.hourly)"""

for line in sample.splitlines():
    for kind, pattern in PATTERNS.items():
        if m := pattern.search(line):
            print(f"{line[:15]}  {kind:12} user={m['user']:6} ip={m['ip']}")
            break
    else:
        print(f"{line[:15]}  (ignored)")