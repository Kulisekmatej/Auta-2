import datetime

def main():
    # Načtení počtu aut od uživatele
    num_cars = int(input("Zadejte počet aut: "))
    cars = []
    for i in range(num_cars):
        cars.append(input(f"Zadejte název auta č.{i+1}: "))

    # Definice základních parametrů
    base_params = ["Cena", "Depreciace (%)"]
    # Získání celkového počtu parametrů (minimálně 2)
    num_params = int(input(f"\nZadejte celkový počet parametrů (min. 2): "))
    if num_params < 2:
        print("Musíte zadat alespoň 2 parametry.")
        return

    # Sestavení seznamu parametrů
    params = base_params.copy()
    for i in range(2, num_params):
        params.append(input(f"Zadejte název parametru č.{i+1}: "))

    # Inicializace matice hodnot: num_params x num_cars
    values = [[0.0] * num_cars for _ in range(num_params)]
    # Načtení hodnot pro každý parametr u každého auta
    for i, p in enumerate(params):
        for j, car in enumerate(cars):
            values[i][j] = float(input(f"Zadejte hodnotu parametru '{p}' pro auto '{car}': "))

    # Získání počtu let sledování
    years = int(input("\nZadejte počet let sledování: "))
    if years <= 0:
        print("Musí být kladný počet let.")
        return

    # Výpočet aktuálního roku
    current_year = datetime.date.today().year

    # Vytvoření tabulky zůstatkových cen: years x num_cars
    price_table = [[0.0] * num_cars for _ in range(years)]
    # Počáteční ceny v prvním roce
    for j in range(num_cars):
        price_table[0][j] = values[0][j]
    # Výpočet cen pro následující roky
    for y in range(1, years):
        for j in range(num_cars):
            dep_rate = values[1][j] / 100.0
            price_table[y][j] = price_table[y-1][j] * (1 - dep_rate)

    # Příprava popisků řádků s roky
    year_labels = [f"Rok {i+1} ({current_year + i})" for i in range(years)]

    # Určení šířek sloupců pro hezké zarovnání
    first_col_w = max(len(label) for label in year_labels)
    col_w = []
    for j, car in enumerate(cars):
        max_price_len = max(len(f"{price_table[y][j]:.2f}") for y in range(years))
        col_w.append(max(len(cars[j]), max_price_len))

    # Výpis tabulky zůstatkových cen
    print("\nTabulka zůstatkových cen po letech:\n")
    # Hlavička s názvy aut
    print(" " * (first_col_w + 1), end="")
    for j, car in enumerate(cars):
        print(f"{car:>{col_w[j]+1}}", end="")
    print()
    # Oddělovací čára
    print("-" * (first_col_w + 1 + sum(w+1 for w in col_w)))
    # Řádky s letopočty a cenami
    for y in range(years):
        print(f"{year_labels[y]:<{first_col_w}} ", end="")
        for j in range(num_cars):
            print(f"{price_table[y][j]:>{col_w[j]+1}.2f}", end="")
        print()

if __name__ == "__main__":
    main()
