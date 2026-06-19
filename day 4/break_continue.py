"""
break - quit the loop 
continue - skip the round 
"""

orders = (200,456.678,933,1089)
for amount in orders:
    if amount>= 1000:
        print(f"we have a big order: rs{amount} stooping")
        break
    print(f"checked amount: rs{amount} is small order")


transactions= [100,2746,65,-354, -453]
total=0
for t in transactions:
    if t<0:
        print(f"skipping refund : (t)")
        continue
    total +=t
print(f"total income: {total}")




#take a input from use pass 1234
# takes more than 3 tries system is blocked 
password=1234
attempts_left=3
while attempts_left>0:
    entered_pin=int(input(f"enter pin . { attempts_left} attempts left"))
    if entered_pin==password:
     print("acess granted")
    break  
    attempts_left-=1
    print("wrong pin")
else:
    print("card blocked")


