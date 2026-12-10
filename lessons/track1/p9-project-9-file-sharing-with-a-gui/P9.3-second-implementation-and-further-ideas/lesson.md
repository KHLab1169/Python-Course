# Second implementation and further ideas

Polish the experience.

## Idea

The second implementation polishes the experience, and the most important fix is **responsiveness**. A fetch can take seconds while peers are asked one by one. If the button handler waits for it, the event loop stops: the window freezes, cannot redraw, and the operating system may call it "not responding".

The solution is to do slow work in a **thread** and keep the main thread free for the window. One rule makes this safe: **only the main thread may touch widgets**. So the worker thread puts its result in a `queue.Queue`, and the window checks the queue regularly with `root.after(100, check)`, a timer that runs a function on the main thread. The worker never touches a widget directly.

Further polish: a status line driven by a `StringVar`, the Fetch button disabled while a fetch is running, a progress message, and remembering the last folder or peer address in a small settings file (project ideas from chapter 19).

## How

- Start slow work with `threading.Thread(target=work, daemon=True).start()`.
- The worker puts results in a `queue.Queue`; it never touches widgets.
- `root.after(100, check_queue)` polls the queue on the main thread, then schedules itself again.
- `button.config(state="disabled")` while working; `"normal"` when done.
- `tk.StringVar` plus `Label(textvariable=...)` for a status line that updates itself.

## Common mistakes

**Doing slow work in a button handler.** The window freezes. Use a thread.

**Updating widgets from the worker thread.** tkinter is not thread-safe and can crash. Pass results through a queue.

**Letting the user start the same job twice.** Disable the button while it runs.

## Key points

- Slow work in a button handler freezes the window.
- Run it in a thread; send results back through a `queue.Queue`.
- Only the main thread touches widgets; `root.after` polls the queue.
- Status lines and disabled buttons tell the user what is happening.
