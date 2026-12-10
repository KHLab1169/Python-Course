# Examples for P9.3

## Worked example: Slow work in a thread, results through a queue

The thread does the slow part and leaves its answer in the queue; root.after keeps checking the queue from the main thread. Tkinter widgets must only be changed from the main thread, so this hand-over is the safe pattern.

## Example 1: The worker-and-queue pattern, without a window

While the worker sleeps, the main loop keeps ticking, which is exactly when a real window redraws and answers clicks. The result arrives through the queue, and only the main thread reads it. In tkinter, `root.after` replaces the hand-written `while` loop.

## Example 2: A responsive window

The worker thread never touches a widget: it only puts a message in the queue. `check_queue` runs on the main thread every 100 milliseconds, updates the status and re-enables the button. Disabling the button prevents a second fetch from starting while one is running.
