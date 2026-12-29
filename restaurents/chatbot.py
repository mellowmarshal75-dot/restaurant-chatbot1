from database import get_connection


def get_response(message):
    text = message.lower().strip()

    conn = get_connection()
    cursor = conn.cursor()

    # Search for a specific restaurant
    cursor.execute("""
        SELECT id, name, cuisine, location, opening_hours, phone
        FROM restaurants
    """)
    restaurants = cursor.fetchall()

    for restaurant in restaurants:
        if restaurant[1].lower() in text:
            if any(word in text for word in
                   ["menu", "food", "serve", "price", "eat"]):

                cursor.execute("""
                    SELECT item_name, price, description
                    FROM menu
                    WHERE restaurant_id = ?
                """, (restaurant[0],))

                items = cursor.fetchall()
                conn.close()

                if not items:
                    return "There are currently no menu items listed."

                result = f"Menu at {restaurant[1]}:\n"

                for item in items:
                    result += (
                        f"\n• {item[0]} - €{item[1]:.2f}"
                        f"\n  {item[2]}\n"
                    )

                return result

            conn.close()
            return (
                f"Restaurant: {restaurant[1]}\n"
                f"Cuisine: {restaurant[2]}\n"
                f"Location: {restaurant[3]}\n"
                f"Opening hours: {restaurant[4]}\n"
                f"Phone: {restaurant[5]}"
            )

    # Search by food item
    cursor.execute("""
        SELECT menu.item_name, menu.price, menu.description,
               restaurants.name
        FROM menu
        JOIN restaurants
        ON menu.restaurant_id = restaurants.id
    """)

    items = cursor.fetchall()

    for item in items:
        if item[0].lower() in text:
            conn.close()
            return (
                f"Yes! {item[3]} serves {item[0]}.\n"
                f"Price: €{item[1]:.2f}\n"
                f"Description: {item[2]}"
            )

    # Search by cuisine
    if any(word in text for word in
           ["italian", "japanese", "turkish", "fast food"]):

        cuisine = next(
            word for word in
            ["italian", "japanese", "turkish", "fast food"]
            if word in text
        )

        cursor.execute("""
            SELECT name, cuisine, location
            FROM restaurants
            WHERE LOWER(cuisine) LIKE ?
        """, (f"%{cuisine}%",))

        results = cursor.fetchall()
        conn.close()

        if results:
            return "Here are restaurants matching your preference:\n" + "\n".join(
                f"• {r[0]} - {r[1]} cuisine, {r[2]}"
                for r in results
            )

        return "Sorry, I couldn't find restaurants for that cuisine."

    # Show all restaurants
    if any(word in text for word in
           ["restaurant", "recommend", "recommendation", "all"]):

        cursor.execute("""
            SELECT name, cuisine, location
            FROM restaurants
        """)

        results = cursor.fetchall()
        conn.close()

        return "Here are our restaurants:\n" + "\n".join(
            f"• {r[0]} - {r[1]} cuisine, {r[2]}"
            for r in results
        )

    conn.close()

    if any(word in text for word in ["hello", "hi", "hey"]):
        return (
            "Hello! Welcome to our Restaurant Assistant. "
            "How can I help you today?"
        )

    return (
        "I'm your Restaurant Assistant! You can ask me about "
        "restaurants, cuisines, menus, food prices and opening hours."
    )