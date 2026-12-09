class Segment:
    def __init__(self, name, description):
        self.name = name
        self.description = description

    def matches(self, customer):
        raise NotImplementedError("Subclasses must implement the matches method.")
    
    def __str__(self):
        return f"{self.name}, {self.description}"

class NewSubscriber(Segment):
    def __init__(self):
        super().__init__("Ny prenumerant", "Välkomstmejl")

    def matches(self, customer):
        return customer.weeks_subscribed <= 4

class FrequentSkipper(Segment):
    def __init__(self):
        super().__init__("Flitig pausare", "Förslag på mindre kasse")

    def matches(self, customer):
        return customer.weeks_subscribed >= 8 and customer.skipped_weeks * 2 >= customer.weeks_subscribed

class FaithfulSubscriber(Segment):
    def __init__(self):
        super().__init__("Trogen prenumerant", "Tack-erbjudande")

    def matches(self, customer):
        return customer.weeks_subscribed >= 26 and customer.skipped_weeks <= 4

class OtherSubscriber(Segment):
    def __init__(self):
        super().__init__("Övriga", "Ingen-kampanj")
   
    def matches(self, customer):
        return True
    