import uuid
import random
import string
from datetime import datetime


def generate_order_id() -> str:
    return f"ORD-{datetime.now().strftime('%Y%m%d%H%M%S')}-{uuid.uuid4().hex[:6].upper()}"


def generate_customer_name() -> str:
    first_names = ["Alex", "Jordan", "Taylor", "Morgan", "Casey", "Riley"]
    last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones"]
    return f"{random.choice(first_names)} {random.choice(last_names)}"


def generate_test_order(order_type: str = "dine_in") -> dict:
    flavors = ["Original Hot", "Lemon Pepper", "Garlic Parmesan", "Mango Habanero", "Mild"]
    sizes = ["6 PC", "10 PC", "15 PC", "20 PC"]
    return {
        "order_id": generate_order_id(),
        "customer_name": generate_customer_name(),
        "order_type": order_type,
        "store_id": "STORE_001",
        "items": [
            {
                "item_id": f"WINGS_{random.choice(sizes).replace(' ', '_')}",
                "name": f"{random.choice(sizes)} Classic Wings",
                "flavor": random.choice(flavors),
                "quantity": random.randint(1, 3),
            }
        ],
        "timestamp": datetime.now().isoformat(),
    }
