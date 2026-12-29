import sqlite3

DB_NAME = "restaurants.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS restaurants (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            cuisine TEXT NOT NULL,
            location TEXT NOT NULL,
            opening_hours TEXT NOT NULL,
            phone TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS menu (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            restaurant_id INTEGER,
            item_name TEXT NOT NULL,
            price REAL NOT NULL,
            description TEXT,
            FOREIGN KEY (restaurant_id) REFERENCES restaurants(id)
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM restaurants")

    if cursor.fetchone()[0] == 0:
        restaurants = [
            ("Roma Restaurant", "Italian", "Nicosia",
             "09:00 - 22:00", "+90 392 111 1111"),
            ("Burger House", "Fast Food", "Kyrenia",
             "10:00 - 23:00", "+90 392 222 2222"),
            ("Sushi World", "Japanese", "Famagusta",
             "11:00 - 22:00", "+90 392 333 3333"),
            ("Anatolia Grill", "Turkish", "Nicosia",
             "09:00 - 23:00", "+90 392 444 4444")
        ]

        cursor.executemany("""
            INSERT INTO restaurants
            (name, cuisine, location, opening_hours, phone)
            VALUES (?, ?, ?, ?, ?)
        """, restaurants)

        menu_items = [
            (1, "Margherita Pizza", 12, "Classic cheese and tomato pizza"),
            (1, "Pepperoni Pizza", 15, "Pizza with pepperoni"),
            (1, "Pasta Alfredo", 14, "Creamy Italian pasta"),
            (2, "Classic Burger", 10, "Beef burger with cheese"),
            (2, "Chicken Burger", 9, "Grilled chicken burger"),
            (2, "French Fries", 4, "Crispy potato fries"),
            (3, "Salmon Sushi", 18, "Fresh salmon sushi"),
            (3, "California Roll", 14, "Crab and avocado sushi"),
            (4, "Adana Kebab", 16, "Traditional Turkish kebab"),
            (4, "Chicken Kebab", 13, "Grilled chicken kebab")
        ]

        cursor.executemany("""
            INSERT INTO menu
            (restaurant_id, item_name, price, description)
            VALUES (?, ?, ?, ?)
        """, menu_items)

    conn.commit()
    conn.close()


if __name__ == "__main__":
    initialize_database()
    print("Restaurant database initialized successfully!")