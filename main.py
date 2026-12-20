import random

from product_manager import ProductManager
from product import Product
from cart import Cart


def main():
    manager = ProductManager()

    manager.add_product(Product("Laptop", 120000, 5))
    manager.add_product(Product("Miš", 2500, 20))
    manager.add_product(Product("Tastatura", 4500, 15))

    print("Dostupni proizvodi:")
    manager.display_products()

    print(f"\nUkupna vrednost inventara: {manager.total_value()} RSD")

    cart = Cart()
    random_products = random.sample(manager.products, min(3, len(manager.products)))
    for product in random_products:
        cart.add_to_cart(product)

    print("\nSadržaj korpe:")
    cart.display_cart()
    print(f"\nUkupna vrednost za naplatu: {cart.total_price()} RSD")


if __name__ == "__main__":
    main()