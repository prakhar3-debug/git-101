"""
f-strings :

"""

#it is used for 

name = "prakhar"
age=45
location="lucknow"


print("you are"+ str(age) + "years old ")
print(f"you are {age} years old ")
print(f"you are {age +1} years old ")

#formatting numbers with f string 
price=2499.5
print(f"price: rs{price:.2f}")
print(f"price:{1000000:,}")
print(f"price{price:,.2f}")