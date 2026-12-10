# Startpunkt, den ska starta programmet, visa menyn och låter användaren välja funktioner.
from customer import Customer

customer1 = Customer("C001", "Hanna Ek", "Örebro", 3, 0, 649.0)

print(customer1)
print(customer1.weekly_price)
print(customer1.describe())



 
from campaign import Campaign


def show_menu():
    print("\n================================")
    print("       MATKASSEN KAMPANJVERKTYG")
    print("================================")
    print("1. Läs in kunder")
    print("2. Visa kunder i ett segment")
    print("3. Skapa kampanjlista")
    print("4. Visa antal kunder per segment")
    print("5. Avsluta")


def main():
    campaign = Campaign()

    while True:
        show_menu()

        choice = input("\nVälj ett alternativ: ")

        if choice == "1":
            print("Läser in kunder...")

        elif choice == "2":
            print("Visar kunder i valt segment...")

        elif choice == "3":
            print("Skapar kampanjlista...")

        elif choice == "4":
            print("Visar statistik...")

        elif choice == "5":
            print("Programmet avslutas.")
            break

        else:
            print("Ogiltigt val. Försök igen.")


if __name__ == "__main__":
    main()
