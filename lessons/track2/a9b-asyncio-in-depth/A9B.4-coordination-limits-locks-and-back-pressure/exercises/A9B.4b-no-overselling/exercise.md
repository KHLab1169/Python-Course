# No overselling

The starter's Stock class reserves items in a warehouse: reserve(n) checks there are at least n items, asks the inventory service to confirm (await self.service.confirm(n), which takes a while), then takes them off the count and returns True. With too few items it returns False.

When many orders arrive at once, it sells items it doesn't have: the count goes below zero. Fix reserve so that concurrent orders can never take more than there is, and so that confirm is only called for orders that succeed. Keep the method's name and what it returns.

## Hints

- Run the code in your head with two orders of 3 and a count of 5: both checks happen before either order takes its items.
- The gap is the await between the check and the update. Make the check, the confirm and the update one step.
- Create an asyncio.Lock in __init__ and put the body of reserve inside async with self.lock.

## Explanation

asyncio only switches tasks at an await, but the await on the service sits right between the check and the update, so other orders can pass the same check meanwhile. The lock turns check, confirm and update into one critical section. It does serialize orders; if that becomes too slow, a real system would move the check into the inventory service itself, as one atomic request.
