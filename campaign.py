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
