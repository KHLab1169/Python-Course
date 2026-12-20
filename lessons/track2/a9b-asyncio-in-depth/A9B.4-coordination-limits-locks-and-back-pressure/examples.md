# Examples for A9B.4

## Worked example: A race without threads

Both withdrawals read the balance of 100 before either wrote it back, because each awaited the bank's reply between the check and the update. With the lock, the second withdrawal waited until the first had finished and then saw the real balance.

## Example 1: A semaphore and an event

The event held all five workers at the starting line until set() released them together. The semaphore then let only two make a request at a time, so the peak never went above two.

## Example 2: Back-pressure with a bounded queue

The producer could get at most two items ahead. After that, each put waited until the slow consumer took an item, so the queue never grew past its limit.
