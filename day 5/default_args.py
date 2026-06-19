"""
default values

"""

def greet(name,greeting ="hi"):
    print(f"{greeting} , {name}")


greet("prakhar")
greet("prakhar", "welcome")


#keyword argument

def book_tickets(name,seat,price):
    print(f"{name}---> seat:{seat}, price: {price}")

book_tickets("prakhar","87-c",345)
book_tickets(name="prakhar", price=3745, seat= "87-c")