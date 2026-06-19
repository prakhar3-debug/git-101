"""
retun -  send value back so that it can be used 
"""

def add(a,b):
    return a+b

total=add(9,7)
print(add(9,7))
print(total)


def safe_divide(a,b):
    if b==0:
       return"cannot be divisble by 0"
    return a/b
totals=safe_divide(2,1)
print(totals)


#functions can also return multiple values
#python puts them in tuple


def min_max_avg(numbers):
    return (min(numbers),max(numbers),sum(numbers)/len(numbers))

    
scores=[65,74,87,39,54]
print(min_max_avg(scores))

low, high ,avg = min_max_avg(scores)
print(f"lowest:{low}, highest:{high}, average:{avg}")