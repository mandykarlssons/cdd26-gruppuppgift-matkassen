# Innehåller klassen Campaign. Läser kunder, placerar dem i segment, visar statistik och skickar kampanjlistor.
from copy import error
import csv

from customer import Customer, InvalidCustomerError
from segment import NewSubscriber, FrequentSkipper, FaithfulSubscriber, OtherSubscriber


class Campaign:
    def __init__(self):   
        self.customers = []
        self.segments = [
            NewSubscriber(),
            FrequentSkipper(),
            FaithfulSubscriber(),
            OtherSubscriber()
        ]
    def load_customers(self, filename):
        try:
            with open(filename, "r", encoding="utf-8") as file:
                reader = csv.DictReader(file)

                required_fields = [
                    "customer_id", 
                    "name", 
                    "city", 
                    "weeks_subscribed", 
                    "skipped_weeks", 
                    "weekly_price"
                    ]
                
                if not all(field in reader.fieldnames for field in required_fields):
                    raise ValueError("CSV-filen saknar nödvändiga fält.")

 
                for row in reader:
                    try:
                        customer_id = row["customer_id"]
                        name = row["name"]
                        city = row["city"]
                        weeks_subscribed = int(row["weeks_subscribed"])
                        skipped_weeks = int(row["skipped_weeks"])
                        weekly_price = float(row["weekly_price"])
 
                        customer = Customer(
                            customer_id,
                            name,
                            city,
                            weeks_subscribed,
                            skipped_weeks,
                            weekly_price
                        )
 
                        self.add_customer(customer)
 
                    except (ValueError, InvalidCustomerError) as error:
                        print(f"Fel vid inläsning av kund: {row['customer_id']}: {error}")
 
        except (FileNotFoundError, ValueError) as error:
            print(f"Fel vid inläsning av fil: {error}")

    def get_customer_segment(self, customer):
        for segment in self.segments:
            if segment.matches(customer):
                return segment

            
    def add_customer(self, customer):
        self.customers.append(customer)

    def get_customers_in_segment(self, selected_segment):
        matching_customers = []

        for customer in self.customers:
            if self.get_customer_segment(customer) == selected_segment:
                matching_customers.append(customer)

        return matching_customers

    def get_segment_counts(self):
        segment_counts = {}
        
        for segment in self.segments:
            count = len(self.get_customers_in_segment(segment))
            segment_counts[segment] = count

        return segment_counts
    def save_campaign_list(self, selected_segment, filename):
        customers = self.get_customers_in_segment(selected_segment)

        try:
            with open(filename, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow([
                    "customer_id",
                    "name",
                    "city",
                    "weeks_subscribed",
                    "skipped_weeks",
                    "weekly_price"
                ])
                for customer in customers:
                    writer.writerow([
                        customer.customer_id,
                        customer.name,
                        customer.city,
                        customer.weeks_subscribed,
                        customer.skipped_weeks,
                        customer.weekly_price
                    ])
        except OSError as error:
            print(f"Fel vid sparande av fil: {error}")
                
 
