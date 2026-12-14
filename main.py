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

            campaign.load_customers("customers.csv")

            print(f"Antal inlästa kunder: {len(campaign.customers)}")
 
        elif choice == "2":

            print("Välj ett segment:")
 
            for i, segment in enumerate(campaign.segments, start=1):

                print(f"{i}. {segment}")
 
            try:

                selected_number = int(input("Välj segment (1-4): "))
 
                if selected_number < 1 or selected_number > 4:

                    print("Ogiltigt val.")

                    continue
 
                selected_segment = campaign.segments[selected_number - 1]

                customers = campaign.get_customers_in_segment(selected_segment)
 
                print(f"\nKunder i segmentet {selected_segment.name}:")
 
                if customers:

                    for customer in customers:

                        print(customer)

                else:

                    print("Det finns inga kunder i detta segment.")
 
            except ValueError:

                print("Du måste ange en siffra.")
 
        elif choice == "3":

            print("Skapa kampanjlista")
 
            for i, segment in enumerate(campaign.segments, start=1):

                print(f"{i}. {segment}")
 
            try:

                selected_number = int(input("Välj segment (1-4): "))
 
                if selected_number < 1 or selected_number > 4:

                    print("Ogiltigt val.")

                    continue
 
                selected_segment = campaign.segments[selected_number - 1]
 
                success = campaign.save_campaign_list(
                    selected_segment,
                    "kampanjlista.csv"
                )
                
                if success:
                    print("Kampanjlistan har sparats.")
                else:
                    print("Kampanjlistan kunde inte sparas.")
 
            except ValueError:

                print("Du måste ange en siffra.")
 
        elif choice == "4":

            print("Antal kunder per segment:")
 
            segment_counts = campaign.get_segment_counts()
 
            for segment, count in segment_counts.items():

                print(f"{segment.name}: {count} kunder")
 
        elif choice == "5":
            print("Programmet avslutas.")
            break
 
        else:
            print("Ogiltigt val. Försök igen.")
 
 
if __name__ == "__main__":
    main()

 