import os
from flask import Flask, render_template, request

app = Flask(__name__)

SPECIAL_BADGES = {
    3: "Bestseller", 14: "Bestseller", 15: "Chef's Special", 22: "Bestseller",
    25: "Chef's Special", 31: "Chef's Special", 40: "Bestseller", 41: "Bestseller"
}

MENU_ITEMS = [
    {"id": 1, "cat": "Burgers", "name": "Classic Beef Burger", "price": 650, "desc": "Juicy grilled beef patty with cheddar."},
    {"id": 2, "cat": "Burgers", "name": "Zinger Crunch Burger", "price": 580, "desc": "Crispy fried chicken with spicy mayo."},
    {"id": 3, "cat": "Burgers", "name": "Double Smash Burger", "price": 890, "desc": "Two smashed beef patties and double cheese."},
    {"id": 4, "cat": "Burgers", "name": "Grilled Chicken Burger", "price": 600, "desc": "Herb-marinated chicken with garlic aioli."},
    {"id": 5, "cat": "Burgers", "name": "Club Sandwich", "price": 620, "desc": "Triple-decker chicken, egg, and fries."},
    {"id": 6, "cat": "Burgers", "name": "Chicken Shawarma Roll", "price": 350, "desc": "Warm pita with garlic chicken and pickles."},
    {"id": 7, "cat": "Burgers", "name": "Loaded Cheese Fries", "price": 450, "desc": "Crispy fries topped with jalapeños and cheddar."},
    {"id": 8, "cat": "Burgers", "name": "Crispy Chicken Wings", "price": 550, "desc": "8pc wings tossed in spicy buffalo glaze."},
    {"id": 9, "cat": "Burgers", "name": "Chicken Nuggets", "price": 480, "desc": "10pc golden tenders with honey mustard."},
    {"id": 10, "cat": "Burgers", "name": "Crispy Fish Burger", "price": 690, "desc": "Tempura fish fillet with tartar sauce."},

    {"id": 11, "cat": "BBQ & Desi", "name": "Chicken Tikka Leg", "price": 480, "desc": "Charcoal-grilled spiced leg with mint chutney."},
    {"id": 12, "cat": "BBQ & Desi", "name": "Malai Boti Plate", "price": 750, "desc": "Creamy boneless chicken cubes."},
    {"id": 13, "cat": "BBQ & Desi", "name": "Beef Seekh Kabab", "price": 680, "desc": "4pc minced beef skewers with spices."},
    {"id": 14, "cat": "BBQ & Desi", "name": "Chicken Biryani", "price": 450, "desc": "Fragrant basmati rice with spicy masala chicken."},
    {"id": 15, "cat": "BBQ & Desi", "name": "Chicken Karahi", "price": 1150, "desc": "Wok-cooked chicken in tomatoes and ginger."},
    {"id": 16, "cat": "BBQ & Desi", "name": "Mutton Karahi", "price": 1850, "desc": "Tender mutton cooked in rich spices."},
    {"id": 17, "cat": "BBQ & Desi", "name": "Chicken Handi", "price": 1250, "desc": "Boneless chicken simmered in creamy gravy."},
    {"id": 18, "cat": "BBQ & Desi", "name": "Reshmi Kabab", "price": 720, "desc": "4pc silky tender chicken skewers."},
    {"id": 19, "cat": "BBQ & Desi", "name": "Garlic Naan", "price": 120, "desc": "Tandoor flatbread brushed with garlic butter."},
    {"id": 20, "cat": "BBQ & Desi", "name": "Roghni Naan", "price": 100, "desc": "Soft sesame-topped clay oven bread."},

    {"id": 21, "cat": "Pizza & Pasta", "name": "Chicken Fajita Pizza", "price": 1290, "desc": "Fajita chicken, peppers, onions, mozzarella."},
    {"id": 22, "cat": "Pizza & Pasta", "name": "Chicken Tikka Pizza", "price": 1290, "desc": "Smoky tikka chunks, red onions, extra cheese."},
    {"id": 23, "cat": "Pizza & Pasta", "name": "Pepperoni Feast Pizza", "price": 1390, "desc": "Beef pepperoni and melted mozzarella."},
    {"id": 24, "cat": "Pizza & Pasta", "name": "Margherita Pizza", "price": 990, "desc": "Tomato basil sauce with pure mozzarella."},
    {"id": 25, "cat": "Pizza & Pasta", "name": "Crown Crust Pizza", "price": 1550, "desc": "Cheese-stuffed crust with creamy chicken."},
    {"id": 26, "cat": "Pizza & Pasta", "name": "Fettuccine Alfredo", "price": 850, "desc": "Creamy parmesan white sauce pasta with chicken."},
    {"id": 27, "cat": "Pizza & Pasta", "name": "Penne Arrabbiata", "price": 750, "desc": "Penne tossed in spicy garlic tomato sauce."},
    {"id": 28, "cat": "Pizza & Pasta", "name": "Beef Lasagna", "price": 920, "desc": "Baked layers of pasta, spiced beef, and cheese."},
    {"id": 29, "cat": "Pizza & Pasta", "name": "Mac & Cheese", "price": 680, "desc": "Baked elbow macaroni in four-cheese sauce."},
    {"id": 30, "cat": "Pizza & Pasta", "name": "Cheesy Garlic Bread", "price": 390, "desc": "4pc toasted baguette with melted mozzarella."},

    {"id": 31, "cat": "Desserts", "name": "Molten Lava Cake", "price": 490, "desc": "Warm chocolate cake with gooey fudge center."},
    {"id": 32, "cat": "Desserts", "name": "Fudge Brownie", "price": 350, "desc": "Rich dark chocolate brownie with walnuts."},
    {"id": 33, "cat": "Desserts", "name": "New York Cheesecake", "price": 550, "desc": "Creamy cheesecake with strawberry compote."},
    {"id": 34, "cat": "Desserts", "name": "Gulab Jamun (2pc)", "price": 220, "desc": "Warm milk-solid dumplings in rose syrup."},
    {"id": 35, "cat": "Desserts", "name": "Shahi Kheer", "price": 280, "desc": "Slow-cooked creamy rice pudding with pistachios."},
    {"id": 36, "cat": "Desserts", "name": "Belgian Waffle", "price": 520, "desc": "Crispy waffle with Nutella and vanilla scoop."},
    {"id": 37, "cat": "Desserts", "name": "Chocolate Chip Cookie", "price": 240, "desc": "Soft-baked jumbo cookie with chocolate chunks."},
    {"id": 38, "cat": "Desserts", "name": "Tiramisu Cup", "price": 540, "desc": "Coffee-soaked ladyfingers with mascarpone cream."},
    {"id": 39, "cat": "Desserts", "name": "Ice Cream Sundae", "price": 420, "desc": "Three scoops with chocolate syrup and nuts."},
    {"id": 40, "cat": "Desserts", "name": "Lotus Biscoff Mousse", "price": 560, "desc": "Velvety caramel biscuit mousse with crumbs."},

    {"id": 41, "cat": "Drinks", "name": "Mint Margarita", "price": 280, "desc": "Refreshing blended mint, lemon, and soda."},
    {"id": 42, "cat": "Drinks", "name": "Oreo Milkshake", "price": 420, "desc": "Thick vanilla shake blended with Oreo cookies."},
    {"id": 43, "cat": "Drinks", "name": "Belgian Chocolate Shake", "price": 450, "desc": "Creamy dark chocolate shake with whipped cream."},
    {"id": 44, "cat": "Drinks", "name": "Fresh Mango Smoothie", "price": 380, "desc": "Chilled seasonal mango blended with yogurt."},
    {"id": 45, "cat": "Drinks", "name": "Strawberry Lemonade", "price": 310, "desc": "Sweet strawberry crush with fresh squeezed lemon."},
    {"id": 46, "cat": "Drinks", "name": "Iced Caramel Latte", "price": 440, "desc": "Chilled espresso poured over milk and caramel."},
    {"id": 47, "cat": "Drinks", "name": "Cold Coffee Frappe", "price": 410, "desc": "Blended iced coffee with chocolate drizzle."},
    {"id": 48, "cat": "Drinks", "name": "Karak Chai", "price": 180, "desc": "Strong aromatic cardamom milk tea served hot."},
    {"id": 49, "cat": "Drinks", "name": "Peach Iced Tea", "price": 290, "desc": "Chilled brewed black tea with peach flavor."},
    {"id": 50, "cat": "Drinks", "name": "Mineral Water (1.5L)", "price": 120, "desc": "Chilled pure drinking water bottle."}
]

for item in MENU_ITEMS:
    item["ribbon"] = SPECIAL_BADGES.get(item["id"], "")
    for ext in ["jpg", "jpeg", "png", "webp"]:
        if os.path.exists(f"static/images/{item['id']}.{ext}"):
            item["img"] = f"/static/images/{item['id']}.{ext}"
            break
    else:
        item["img"] = f"/static/images/{item['id']}.jpg"

cart_quantities = {}


@app.route("/", methods=["GET", "POST"])
def home():
    selected_cat = request.args.get("cat", "All")
    search_query = request.args.get("q", "").lower()
    sort_by = request.args.get("sort", "default")

    if request.method == "POST":
        action = request.form.get("action")
        if action == "add":
            iid = int(request.form.get("item_id"))
            cart_quantities[iid] = cart_quantities.get(iid, 0) + 1
        elif action == "decrease":
            iid = int(request.form.get("item_id"))
            if cart_quantities.get(iid, 0) > 1:
                cart_quantities[iid] -= 1
            else:
                cart_quantities.pop(iid, None)
        elif action == "clear":
            cart_quantities.clear()
    filtered = [
        i for i in MENU_ITEMS
        if (selected_cat == "All" or i["cat"] == selected_cat)
        and (search_query in i["name"].lower() or search_query in i["desc"].lower())
    ]
    if sort_by == "low":
        filtered.sort(key=lambda x: x["price"])
    elif sort_by == "high":
        filtered.sort(key=lambda x: x["price"], reverse=True)

    prices = {i["id"]: i["price"] for i in MENU_ITEMS}
    total_items = sum(cart_quantities.values())
    total_bill = sum(prices[iid] * qty for iid, qty in cart_quantities.items())

    return render_template(
        "index.html", items=filtered, selected_cat=selected_cat,
        search_query=search_query, sort_by=sort_by,
        cart_quantities=cart_quantities, total_items=total_items, total_bill=total_bill
    )
if __name__ == "__main__":
    app.run(debug=True)