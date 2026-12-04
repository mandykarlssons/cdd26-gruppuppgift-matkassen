# Startpunkt, den ska starta programmet, visa menyn och låter användaren välja funktioner.
from customer import Customer

customer1 = Customer("C001", "Hanna Ek", "Örebro", 3, 0, 649.0)

print(customer1)
print(customer1.weekly_price)
print(customer1.describe())
