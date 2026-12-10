# Ask questions

Write a menu program that lets the user list foods under a calorie limit, search by name, or add a food.

## Hints

- Use a while True loop that prints a small menu, reads a choice with input(), and breaks when the user picks quit.
- Write one function per menu choice, each taking the connection: list_under(conn), search(conn), add_food(conn).
- For searching, use LIKE with a placeholder: "WHERE name LIKE ?", (f"%{text}%",). Remember conn.commit() after adding a food.

## Explanation

Each menu choice is a small function, and a dictionary maps the typed choice to the function, which keeps the loop short. LIKE with % on both sides finds the text anywhere in the name, and it still uses a placeholder so the input stays safe. Forgetting conn.commit() after adding makes new foods disappear the next time you start the program.
