secret = 'open sesame'
attempts = 0
guess = ''                      # a starting value so the loop condition can be checked

# Keep looping while the guess is wrong
while guess != secret:
    guess = input('Password: ')
    attempts += 1

print('Welcome! That took', attempts, 'attempt(s).')

# Sample run:
# Password: abc
# Password: open sesame
# Welcome! That took 2 attempt(s).