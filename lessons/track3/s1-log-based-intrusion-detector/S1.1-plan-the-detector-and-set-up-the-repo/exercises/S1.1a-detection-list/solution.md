# Detections

What intrusion-watch flags in **my own** server logs, and the signal it uses.
All addresses below are from the documentation ranges (192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24).

| Pattern | Example log line | Signal |
|---|---|---|
| Repeated failed SSH logins | `Nov  3 21:14:07 web1 sshd[2104]: Failed password for root from 203.0.113.7 port 51544 ssh2` | 5 or more failures from one IP within 60 s |
| Many usernames from one address | `Nov  3 21:14:04 web1 sshd[2101]: Failed password for invalid user oracle from 203.0.113.7 port 51530 ssh2` | 4 or more distinct usernames from one IP within 5 min |
| Logins for users that do not exist | `Nov  3 21:16:02 web1 sshd[2171]: Invalid user ubuntu from 198.51.100.40 port 40022` | Counted as a failed login for the two rules above |
| Burst of 404 responses | `198.51.100.77 - - [03/Nov/2026:21:17:00 -0500] "GET /old/page-1 HTTP/1.1" 404 153 "-" "curl/8.5"` | 10 or more 401/403/404 responses to one IP within 60 s |
| Burst of 401 responses | `198.51.100.90 - - [03/Nov/2026:21:18:00 -0500] "POST /login HTTP/1.1" 401 64 "-" "Mozilla/5.0"` | Same error-burst rule, so a login form being hammered is caught |

## False positives to expect

- Me mistyping my own password a few times: thresholds are set above normal mistakes, and my home IP goes on the allowlist.
- A broken link on my own site causing many 404s from one visitor: the error-burst rule reports it, which is still useful to know.

## Out of scope

- Blocking traffic. The tool reports and alerts; a human decides what to do.
- Anything that is not in my logs (network traffic, other people's systems).