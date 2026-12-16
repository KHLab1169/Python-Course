# Stay responsive

Make long fetches run without freezing the window.

## Hints

- Move the slow fetch call into its own method and run it with threading.Thread(target=..., args=(name,), daemon=True).
- The thread must not change any widget. Have it put (name, error or None) into a queue.Queue instead, and give it its own ServerProxy.
- Write a check_results method that reads the queue with get_nowait(), updates the status, list and button, and calls self.after(100, self.check_results) to run again. Disable the button while a fetch is running.

## Explanation

The window stays responsive because the main thread never waits for the network: it only checks the queue ten times a second. Tkinter is not safe to use from other threads, so the worker passes its result back through the queue and the main thread does all the drawing. Disabling the button prevents a second click from starting overlapping fetches. Forgetting to re-enable it in the error path is the usual bug.

## Checklist

- Make long fetches run without freezing the window
- The window can be moved and resized while a slow fetch runs
- Only the main thread touches widgets: the worker hands its result back through a queue
- It runs from a fresh start without errors
- The code is split into functions with clear names, and has no leftover debug prints
