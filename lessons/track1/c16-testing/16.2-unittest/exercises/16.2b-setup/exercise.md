# setUp

Test your Account class with a setUp method that creates a fresh account for each test.

## Hints

- setUp(self) is a special method that unittest runs before each test method.
- Create the account in setUp and store it as self.account, then use self.account in every test.
- Write tests for deposit, withdraw, withdrawing too much (assertRaises) and check the balance did not change after a refused withdrawal.

## Explanation

Because setUp runs before every test, each test gets its own fresh account with 100 in it, and one test's deposit can never affect another test. A common mistake is creating the account once at class level, which makes tests depend on the order they run in.
