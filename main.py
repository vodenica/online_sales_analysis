import random

from product_manager import ProductManager
from product import Product
from cart import Cart


def main():
    manager = ProductManager()

    manager.add_product(Product("Laptop Pro", 130000, 3))
    manager.add_product(Product("Miš - Bluetooth", 3000, 10))
    manager.add_product(Product("Tastatura - Bluetooth", 6000, 8))

    cart = Cart()
    random_products = random.sample(manager.products, min(3, len(manager.products)))
    for product in random_products:
        cart.add_to_cart(product)

    print("\nSadržaj korpe:")
    cart.display_cart()
    print(f"\nUkupna vrednost za naplatu: {cart.total_price()} RSD")


if __name__ == "__main__":
    main()
