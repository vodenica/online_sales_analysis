from product_manager import ProductManager
from product import Product


def main():
    manager = ProductManager()

    manager.add_product(Product("Laptop", 120000, 5))
    manager.add_product(Product("Miš", 2500, 20))
    manager.add_product(Product("Tastatura", 4500, 15))

    print("Dostupni proizvodi:")
    manager.display_products()

    print(f"\nUkupna vrednost inventara: {manager.total_value()} RSD")


if __name__ == "__main__":
    main()