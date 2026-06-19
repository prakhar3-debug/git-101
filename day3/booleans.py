"""" 
booleans - the true/ false data types that power decision 
"""

is_raining = True
is_sunny =False
print(is_raining)
print(is_sunny)
print("type ==>", type(is_raining))

real_bool = True
fake_bool = "true" 

print(type(real_bool))
print(type(fake_bool))

#boolean usally comes from ques

age= 20
is_adult= age >= 18
print("is_adult?", is_adult)


#task : take user age input and tell if they 
# can vote or not 
# (ghr pe krna)

#age= input("enter your age")










#homework 


#under the hood true is 1 , false is 0 
print(True+True)
print(False+ 21 )
print(int(True), int(False))


#typecast to bool - for truthness
print(bool(1))
print(bool(0))
print(bool("ho"))
print(bool(""))
print(bool(None))

print(bool("0"))