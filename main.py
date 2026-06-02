import sqlite3

connection = sqlite3.connect("FruitBasket.sq3")
cur = connection.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS Fruits (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    color TEXT
)
""")

cur.execute("INSERT INTO Fruits (name, color) VALUES ('Яблуко', 'Червоне')")
cur.execute("INSERT INTO Fruits (name, color) VALUES ('Банан', 'Жовтий')")
cur.execute("INSERT INTO Fruits (name, color) VALUES ('Апельсин', 'Помаранчевий')")

cur.execute("UPDATE Fruits SET color = 'Зелене' WHERE name = 'Яблуко'")

print("Жовті фрукти:")
cur.execute("SELECT * FROM Fruits WHERE color = 'Жовтий'")
for fruit in cur.fetchall():
    print(fruit)

print("\nУсі фрукти:")
cur.execute("SELECT * FROM Fruits")
for fruit in cur.fetchall():
    print(fruit)

connection.commit()
connection.close()