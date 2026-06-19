"""
exersize2 - 
"""


"""print number from 1 to 20 
divisbile from3 write frizz
from 5 byzz
both frizz buzz"""


for number in range(1,24):
    if number%3 and number%5 ==0:
       print("fizzbuzz")
    elif number%3==0:
        print("frizz")
    elif number%5==0:
        print("buzz")
    else:
        print(number)    



