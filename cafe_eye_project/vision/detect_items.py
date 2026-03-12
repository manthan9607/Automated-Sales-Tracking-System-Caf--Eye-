
import random

menu = [
    {"name":"Coffee","price":120},
    {"name":"Sandwich","price":180},
    {"name":"Pastry","price":150},
    {"name":"Burger","price":200}
]

def detect_items():
    # Placeholder for real computer vision model
    detected = random.sample(menu, random.randint(1,3))
    return detected
