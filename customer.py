
class Customer:
    def __init__(self, customer_id, name, city, weeks_subscribed, skipped_weeks, weekly_price):
        # Validering
        if not customer_id:
            raise ValueError("Customer ID cannot be empty.")
        if not name:
            raise ValueError("Name cannot be empty.")
        if weeks_subscribed < 0:
            raise ValueError("Weeks subscribed cannot be negative.")
        if skipped_weeks < 0 or skipped_weeks > weeks_subscribed:
            raise ValueError("Invalid skipped weeks.")

        # Attribut
        self.customer_id = customer_id
        self.name = name
        self.city = city
        self.weeks_subscribed = weeks_subscribed
        self.skipped_weeks = skipped_weeks
        self.weekly_price = weekly_price

    @property
    def weekly_price(self):
        return self._weekly_price

    @weekly_price.setter
    def weekly_price(self, value):
        if not isinstance(value, (int, float)):
            raise ValueError("Weekly price must be a number.")
        if value <= 0:
            raise ValueError("Weekly price must be greater than 0.")
        self._weekly_price = value

    def __str__(self):
        return f"{self.name} ({self.customer_id}) - {self.city}"

    def describe(self):
        return f"Customer: {self.name}, ID: {self.customer_id}"

customer1 = Customer("C001", "Hanna Ek", "Örebro", 3, 0, 649.0)

print(customer1)
print(customer1.weekly_price)
print(customer1.describe())
