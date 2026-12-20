import asyncio


class Account:
    def __init__(self, balance):
        self.balance = balance
        self.lock = asyncio.Lock()

    async def withdraw_unsafe(self, amount):
        if self.balance >= amount:
            await asyncio.sleep(0.01)  # ask the bank to move the money
            self.balance -= amount
            return True
        return False

    async def withdraw(self, amount):
        async with self.lock:  # check and act as one step
            return await self.withdraw_unsafe(amount)


async def main():
    account = Account(100)
    results = await asyncio.gather(account.withdraw_unsafe(80), account.withdraw_unsafe(80))
    print("without a lock:", results, "balance", account.balance)

    account = Account(100)
    results = await asyncio.gather(account.withdraw(80), account.withdraw(80))
    print("with a lock:   ", results, "balance", account.balance)


asyncio.run(main())
