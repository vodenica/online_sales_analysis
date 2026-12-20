# Online Sales Analysis

Final Project – Rad sa GitHub-om i Python-om

## Opis projekta

Ovaj projekat predstavlja funkcionalan Python sistem za analizu prodajnih podataka u online prodavnici. Koristi napredne OOP koncepte za modelovanje proizvoda, upravljanje inventarom i korpu kupca, kao i GitHub za upravljanje verzijama i timsku saradnju.

## Klase

### `Product` (`product.py`)
Modeluje jedan proizvod u online prodavnici.

**Atributi:**
- `name` — naziv proizvoda
- `price` — cena proizvoda
- `quantity` — količina proizvoda na lageru

**Metodi:**
- `display_info()` — prikazuje informacije o proizvodu
- `update_quantity(nova_kolicina)` — ažurira količinu proizvoda

### `ProductManager` (`product_manager.py`)
Upravlja listom svih dostupnih proizvoda.

**Atributi:**
- `products` — lista svih dostupnih proizvoda

**Metodi:**
- `add_product(proizvod)` — dodaje proizvod u listu
- `display_products()` — prikazuje sve dostupne proizvode
- `total_value()` — vraća ukupnu vrednost inventara (cena × količina)
- `remove_product(naziv)` — uklanja proizvod iz liste prema imenu

### `Cart` (`cart.py`)
Upravlja korpom kupca.

**Atributi:**
- `cart_items` — lista proizvoda u korpi

**Metodi:**
- `add_to_cart(proizvod)` — dodaje proizvod u korpu
- `total_price()` — računa ukupnu vrednost korpe (iznos za naplatu)
- `display_cart()` — prikazuje sadržaj korpe

## Funkcionalnosti

1. Rad sa proizvodima: dodavanje, prikaz, ažuriranje količine i uklanjanje
2. Upravljanje korpom kupca: dodavanje proizvoda, prikaz sadržaja i izračunavanje ukupne vrednosti za naplatu
3. Analiza inventara: prikaz svih proizvoda i ukupne vrednosti inventara

## Pokretanje

```bash
python main.py
```

## Struktura projekta

```
online_sales_analysis/
├── main.py          - Glavni skript sa primerom korišćenja
├── product.py       - Klasa Product
├── product_manager.py - Klasa ProductManager
├── cart.py          - Klasa Cart
├── README.md        - Ovaj fajl
├── .gitignore       - Ignorisani fajlovi (config.json, snimci ekrana)
└── config.json      - Testna konfiguraciona datoteka (nije trackovana)
```

## GitHub

Repozitorijum je dostupan na GitHubu za praćenje verzija i saradnju.
