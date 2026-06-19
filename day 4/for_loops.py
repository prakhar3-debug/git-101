"""
for loops - run the body once for each item in a collection
"""

for ch in "hindi":
     print("letter", ch)

     students =["asha","rohan","chetan","maurya"]

     for student in students:
          print("welcome",students)


#total cart value calculator 

cart_prices = [300,499,88,2000]
total=0

"""*for price in cart_prices:
     total += price 
print(f"total cart amount : {total}")

leaderboard=["asha","ben","charles"]

for rank,name in enumerate(leaderboard,start=5):
      print(f"{rank}:{name}")"""

#task: for agiven list of prices  create a new list 

for price in cart_prices: 
  total += price*0.10

print(f"  discounted cart amount:{total}")