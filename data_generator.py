import csv
import random
from datetime import datetime, timedelta
from pathlib import Path


NUM_CUSTOMERS = 100
NUM_PRODUCTS = 50
NUM_ORDERS = 200
MAX_ITEMS_PER_ORDER = 5


def random_date(start_days_ago=365, end_days_ago=0):
    start = datetime.now() - timedelta(days=start_days_ago)
    end = datetime.now() - timedelta(days=end_days_ago)
    return start + (end - start) * random.random()


def generate_customers(n):
    first_names = [
        "Alex", "Sam", "Jordan", "Taylor", "Morgan", "Casey", "Riley", "Drew",
        "Jamie", "Robin", "Chris", "Pat", "Avery", "Quinn", "Reese",
    ]
    last_names = [
        "Smith", "Johnson", "Williams", "Brown", "Jones", "Miller", "Davis",
        "Garcia", "Rodriguez", "Wilson",
    ]
    cities = ["New York", "San Francisco", "Chicago", "Seattle", "Austin", "Boston", "Denver"]
    countries = ["USA"]

    customers = []
    for i in range(1, n + 1):
        fn = random.choice(first_names)
        ln = random.choice(last_names)
        cid = f"C{i:04d}"
        email = f"{fn.lower()}.{ln.lower()}{i}@example.com"
        signup = random_date(900, 0).date().isoformat()
        city = random.choice(cities)
        country = random.choice(countries)
        customers.append(
            {
                "customer_id": cid,
                "first_name": fn,
                "last_name": ln,
                "email": email,
                "signup_date": signup,
                "city": city,
                "country": country,
            }
        )
    return customers


def generate_products(n):
    adjectives = ["Ultra", "Pro", "Eco", "Smart", "Mini", "Power", "Max", "Classic"]
    nouns = ["Speaker", "Headphones", "Keyboard", "Mouse", "Charger", "Backpack", "Monitor", "Camera"]
    categories = ["Electronics", "Accessories", "Audio", "Computers"]

    products = []
    for i in range(1, n + 1):
        pid = f"P{i:04d}"
        name = f"{random.choice(adjectives)} {random.choice(nouns)}"
        category = random.choice(categories)
        price = round(random.uniform(10, 500), 2)
        stock = random.randint(0, 200)
        products.append(
            {
                "product_id": pid,
                "name": name,
                "category": category,
                "price": price,
                "stock": stock,
            }
        )
    return products


def generate_orders(customers, products, n):
    orders = []
    order_items = []
    statuses = ["completed", "shipped", "processing", "cancelled"]
    oi_counter = 1

    for i in range(1, n + 1):
        oid = f"O{i:05d}"
        customer = random.choice(customers)
        order_date = random_date(365, 0)
        num_items = random.randint(1, MAX_ITEMS_PER_ORDER)
        items = []
        total = 0.0

        # pick products without replacement for items in this order where possible
        product_choices = random.sample(products, k=min(num_items, len(products)))
        for p in product_choices:
            qty = random.randint(1, 3)
            unit_price = p["price"]
            line_total = round(unit_price * qty, 2)
            items.append({
                "order_item_id": f"OI{oi_counter:06d}",
                "order_id": oid,
                "product_id": p["product_id"],
                "quantity": qty,
                "unit_price": unit_price,
                "line_total": line_total,
            })
            oi_counter += 1
            total += line_total

        total = round(total, 2)
        status = random.choices(statuses, weights=[6, 3, 3, 1], k=1)[0]

        orders.append(
            {
                "order_id": oid,
                "customer_id": customer["customer_id"],
                "order_date": order_date.date().isoformat(),
                "total_amount": total,
                "status": status,
            }
        )

        order_items.extend(items)

    return orders, order_items


def generate_reviews(customers, products, max_reviews=None):
    reviews = []
    if max_reviews is None:
        max_reviews = int(len(customers) * 1.5)
    rid = 1
    review_texts = [
        "Very satisfied.",
        "Good value for money.",
        "Met expectations.",
        "Not as described.",
        "Excellent quality!",
        "Would buy again.",
        "Average product.",
    ]

    for _ in range(max_reviews):
        customer = random.choice(customers)
        product = random.choice(products)
        rating = random.randint(1, 5)
        text = random.choice(review_texts)
        rdate = random_date(365, 0).date().isoformat()
        reviews.append(
            {
                "review_id": f"R{rid:06d}",
                "product_id": product["product_id"],
                "customer_id": customer["customer_id"],
                "rating": rating,
                "review_text": text,
                "review_date": rdate,
            }
        )
        rid += 1

    return reviews


def write_csv(path: Path, rows, fieldnames):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for r in rows:
            writer.writerow(r)


def main(out_dir: Path = Path(".")):
    out_dir = Path(out_dir)

    customers = generate_customers(NUM_CUSTOMERS)
    products = generate_products(NUM_PRODUCTS)
    orders, order_items = generate_orders(customers, products, NUM_ORDERS)
    reviews = generate_reviews(customers, products, max_reviews=int(NUM_PRODUCTS * 3))

    # file paths
    customers_fp = out_dir / "customers.csv"
    products_fp = out_dir / "products.csv"
    orders_fp = out_dir / "orders.csv"
    order_items_fp = out_dir / "order_items.csv"
    reviews_fp = out_dir / "reviews.csv"

    write_csv(customers_fp, customers, ["customer_id", "first_name", "last_name", "email", "signup_date", "city", "country"])
    write_csv(products_fp, products, ["product_id", "name", "category", "price", "stock"])
    write_csv(orders_fp, orders, ["order_id", "customer_id", "order_date", "total_amount", "status"])
    write_csv(order_items_fp, order_items, ["order_item_id", "order_id", "product_id", "quantity", "unit_price", "line_total"])
    write_csv(reviews_fp, reviews, ["review_id", "product_id", "customer_id", "rating", "review_text", "review_date"])

    print(f"Wrote {len(customers)} customers to {customers_fp}")
    print(f"Wrote {len(products)} products to {products_fp}")
    print(f"Wrote {len(orders)} orders to {orders_fp}")
    print(f"Wrote {len(order_items)} order_items to {order_items_fp}")
    print(f"Wrote {len(reviews)} reviews to {reviews_fp}")


if __name__ == "__main__":
    workspace_root = Path(__file__).parent
    main(workspace_root)

import csv
import random
import uuid
from faker import Faker
from datetime import datetime, timedelta
import os

fake = Faker()

# Output directory
output_dir = "ecommerce_data"
os.makedirs(output_dir, exist_ok=True)

# Generate Customers
customers = []
for i in range(1, 101):
    customers.append({
        "customer_id": i,
        "name": fake.name(),
        "email": fake.email(),
        "address": fake.address().replace("\n", ", "),
        "signup_date": fake.date_between(start_date='-2y', end_date='today')
    })

# Generate Products
products = []
for i in range(1, 51):
    products.append({
        "product_id": i,
        "name": fake.word().capitalize() + " " + fake.word().capitalize(),
        "category": random.choice(["Electronics", "Clothing", "Books", "Home", "Toys"]),
        "price": round(random.uniform(5.0, 500.0), 2),
        "stock": random.randint(10, 100)
    })

# Generate Orders
orders = []
for i in range(1, 201):
    customer = random.choice(customers)
    orders.append({
        "order_id": i,
        "customer_id": customer["customer_id"],
        "order_date": fake.date_between(start_date=customer["signup_date"], end_date='today'),
        "status": random.choice(["Processing", "Shipped", "Delivered", "Cancelled"])
    })

# Generate Order Items
order_items = []
order_item_id = 1
for order in orders:
    num_items = random.randint(1, 5)
    product_ids = random.sample([p["product_id"] for p in products], num_items)
    for pid in product_ids:
        quantity = random.randint(1, 3)
        product = next(p for p in products if p["product_id"] == pid)
        order_items.append({
            "order_item_id": order_item_id,
            "order_id": order["order_id"],
            "product_id": pid,
            "quantity": quantity,
            "price": product["price"]
        })
        order_item_id += 1

# Generate Reviews
reviews = []
review_id = 1
for order in orders:
    if order["status"] == "Delivered" and random.random() < 0.5:
        reviewed_products = [item for item in order_items if item["order_id"] == order["order_id"]]
        for item in reviewed_products:
            reviews.append({
                "review_id": review_id,
                "customer_id": order["customer_id"],
                "product_id": item["product_id"],
                "rating": random.randint(1, 5),
                "review_text": fake.sentence(),
                "review_date": fake.date_between(start_date=order["order_date"], end_date='today')
            })
            review_id += 1

# Write CSVs
def write_csv(filename, fieldnames, rows):
    with open(os.path.join(output_dir, filename), mode='w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

write_csv("customers.csv", customers[0].keys(), customers)
write_csv("products.csv", products[0].keys(), products)
write_csv("orders.csv", orders[0].keys(), orders)
write_csv("order_items.csv", order_items[0].keys(), order_items)
if reviews:
    write_csv("reviews.csv", reviews[0].keys(), reviews)

print("CSV files generated in 'ecommerce_data' directory.")