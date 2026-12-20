class Product:
    """Klasa koja modeluje proizvod u online prodavnici.

    Atributi:
        name (str): Naziv proizvoda.
        price (float): Cena proizvoda.
        quantity (int): Količina proizvoda na lageru.
    """

    def __init__(self, name: str, price: float, quantity: int):
        self.name = name
        self.price = price
        self.quantity = quantity

    def display_info(self):
        """Prikazuje informacije o proizvodu."""
        print(f"Proizvod: {self.name}, Cena: {self.price} RSD, Količina: {self.quantity}")

    def update_quantity(self, new_quantity: int):
        """Ažurira količinu proizvoda."""
        self.quantity = new_quantity
        print(f"Količina proizvoda '{self.name}' ažurirana na {self.quantity}.")