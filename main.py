 
from campaign import Campaign


def show_menu():
    
    print("MATKASSEN KAMPANJVERKTYG")
    print("1. Läs in kunder")
    print("2. Visa kunder i ett segment")
    print("3. Skapa kampanjlista")
    print("4. Visa antal kunder per segment")
    print("5. Avsluta")


def main():
    campaign = Campaign()

    while True:
        show_menu()

        choice = input("Välj ett alternativ: ")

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
