def act_price(pro:dict):
    return pro["price"] * (1 - pro["discount"])

if __name__ == "__main__":
    products = [
        {"name": "Cola", "price": 100, "discount": 0.1},
        {"name": "Car", "price": 200, "discount": 0.2},
        {"name": "Pepsi", "price": 300, "discount": 0.15},
        {"name": "Water", "price": 50, "discount": 0}
    ]
    for product in products:
        print(f"{product['name']}: {act_price(product)}")
    