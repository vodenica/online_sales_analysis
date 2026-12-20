from product_manager import ProductManager
from product import Product


def main():
    manager = ProductManager()

    manager.add_product(Product("Laptop Pro", 130000, 3))
    manager.add_product(Product("Miš bez žice", 3000, 10))
    manager.add_product(Product("Tastatura mehanička", 6000, 8))


if __name__ == "__main__":
    main()