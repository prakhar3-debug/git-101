""""
logicaloperators - and/or/ not
combine boolean into one 
"""
age= 45 
salary= 34000
print(age>=18 and salary>=25000)
print(age>=18 and salary>=100000)

is_weekend =False
is_holiday= True

print(is_weekend or is_holiday )

print(not True)
print(not age>=23)

print("----and----")
print(True and True, True and False, False and False)
print("----or-----")
print(True or False, False or False, True or True)


#precedance
#not> and > or 

print( True or False and False)
print((True or False)and False)