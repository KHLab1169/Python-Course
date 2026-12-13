secret = 'open sesame'
attempts = 1
guess = ''
while guess != secret:
    guess = input('Password: ')
    attempts += 1
print('Welcome! That took', attempts, 'attempt(s).')
