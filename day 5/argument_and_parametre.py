"""
parametre (name in def) - argument (value you pass)"""

def greet(name):
    """ great one person by name """
    print(f"hello {name}")
greet("ben")

#argument can be expressions

raw="   chetan  "
greet(raw.strip().title())


#multiple parametre -> matched by positions 


def book_ticket(name,seat,price):
    """ printing  name of person and seat and price """
    print(f"name: {name}, seat--> {seat}, price rs {price}")

book_ticket("prakhar","28-c","1234567")


orders=[101,102,103]


def order_id(order):
    """ taking order id of the order mentioned"""
    print(f"Order{order_id} is confirmed for delivery")

for order in orders:
    order_id(orders)