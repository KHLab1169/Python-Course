# Clear a Bandit report

Example 2 is a small backup tool with seven Bandit findings. Run Bandit on it, then fix every finding with the safe pattern rather than a nosec comment. The one exception is urlopen (B310): make download refuse anything but https:// addresses, then mark that line as reviewed with # nosec B310 and the reason on the line above. The fixes: extract archives only after checking every member stays inside the target folder; keep certificate checks on; use SHA-256 instead of MD5; make tokens with the secrets module; replace the assert that guards deleting with a real check; and create temporary files safely. Keep the functions' names and what they return.

Write test_backup.py that checks the behaviour the fixes must keep and the attacks they must stop: an archive with a ../ member is refused, download refuses a file:// or http:// address, the token is 32 hex characters and differs between calls, and delete_backup refuses a name outside the backup folder even when Python runs with -O.

## Hints

- Bandit's message for each finding links to a page with the fix; the test id tells you which.
- For tar files: for each member, resolve os.path.join(target, member.name) and check it starts with the resolved target plus os.sep; Python 3.12 also has extractall(target, filter="data").
- secrets.token_hex(16) gives 32 hex characters.
- python -O removes assert statements, which is exactly why Bandit warns about them (B101).

## Explanation

Every finding had a safe form that's no longer than the original. The archive check stops "tar slip", where a member named ../../.bashrc writes outside the target folder. secrets uses the operating system's cryptographic generator, which random doesn't; an assert vanishes under -O, so a security check must be an if. After the fixes Bandit has nothing left to report, and the tests keep it that way.

## Checklist

- Bandit reports nothing for the fixed file; the only nosec is B310, after a scheme check
- Archives with members outside the target are refused
- Tokens come from secrets; the delete check works under python -O
- test_backup.py covers the behaviour and the attacks
