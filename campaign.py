# Innehåller klassen Campaign. Läser kunder, placerar dem i segment, visar statistik och skickar kampanjlistor.
from customer import Customer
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
