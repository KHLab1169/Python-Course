# Examples for S1.3

## Worked example: How log rotation looks from inside a program

After logrotate renames the file, your open handle still points at the old one and sees nothing new. Comparing the inode of the path with the inode of your open handle is how tail -F knows to reopen.

## Example 1: A follower that survives rotation and truncation

The follower started at the end, so the old line was skipped. "thr" waited in the buffer until its newline arrived. After rotation it drained the last line of the renamed file before switching to the new one by inode, and after truncation it started again from the top. No line was lost or repeated.

## Example 2: Alerts to a webhook that never crash the detector

The first alert reached the local stand-in webhook as JSON. The second endpoint was unreachable; the error was reported and swallowed, so a chat-service outage can never stop the detector from watching. The console line is always printed first, so nothing is lost.
