from product import Product


class ProductManager:
    """Upravlja listom dostupnih proizvoda u online prodavnici.

    Atributi:
        products (list[Product]): Lista svih dostupnih proizvoda.
    """

    def __init__(self):
        self.products = []

    def add_product(self, product: Product):
        """Dodaje proizvod u listu dostupnih proizvoda."""
        self.products.append(product)

    def display_products(self):
        """Prikazuje sve dostupne proizvode."""
        if not self.products:
            print("Nema dostupnih proizvoda.")
            return
        for product in self.products:
            product.display_info()

    def total_value(self):
        """Vraća ukupnu vrednost svih proizvoda (cena * količina)."""
        return sum(product.price * product.quantity for product in self.products)