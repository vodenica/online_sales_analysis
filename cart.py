from product import Product


class Cart:
    """Klasa koja upravlja korpom kupca.

    Atributi:
        cart_items (list[Product]): Lista proizvoda u korpi.
    """

    def __init__(self):
        self.cart_items = []

    def add_to_cart(self, product: Product):
        """Dodaje proizvod u korpu."""
        self.cart_items.append(product)

    def total_price(self):
        """Računa ukupnu vrednost korpe (iznos za naplatu)."""
        return sum(product.price for product in self.cart_items)

    def display_cart(self):
        """Prikazuje sadržaj korpe."""
        if not self.cart_items:
            print("Korpa je prazna.")
            return
        for product in self.cart_items:
            product.display_info()