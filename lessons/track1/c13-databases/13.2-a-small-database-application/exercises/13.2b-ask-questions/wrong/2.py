import sqlite3


def setup(conn):
    conn.execute("CREATE TABLE IF NOT EXISTS foods (name TEXT, calories INTEGER)")
    if conn.execute("SELECT COUNT(*) FROM foods").fetchone()[0] == 0:
        conn.executemany("INSERT INTO foods VALUES (?, ?)",
                         [("apple", 95), ("banana", 105), ("bagel", 245), ("yogurt", 150)])
        conn.commit()


def show(rows):
    if not rows:
        print("  Nothing found.")
    for name, calories in rows:
        print(f"  {name:12} {calories:4} kcal")


def list_under(conn):
    limit = int(input("Calorie limit: "))
    show(conn.execute("SELECT name, calories FROM foods WHERE calories >= ? ORDER BY calories",
                      (limit,)).fetchall())


def search(conn):
    text = input("Name contains: ")
    show(conn.execute("SELECT name, calories FROM foods WHERE name LIKE ? ORDER BY name",
                      (f"%{text}%",)).fetchall())


def add_food(conn):
    name = input("Food name: ").strip().lower()
    calories = int(input("Calories: "))
    conn.execute("INSERT INTO foods VALUES (?, ?)", (name, calories))
    conn.commit()
    print(f"  Added {name}.")


def main():
    conn = sqlite3.connect("foods.db")
    setup(conn)
    actions = {"1": list_under, "2": search, "3": add_food}
    while True:
        choice = input("\n1) Under a limit  2) Search  3) Add  4) Quit\nChoice: ")
        if choice == "4":
            break
        action = actions.get(choice)
        if action is None:
            print("  Please choose 1, 2, 3 or 4.")
            continue
        try:
            action(conn)
        except ValueError:
            print("  Please type a whole number.")
    conn.close()


if __name__ == "__main__":
    main()
