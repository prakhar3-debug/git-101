#falsy value

print(bool(0))
print(bool(0.0))
print(bool(""))
print(bool(None))
print(bool([]))

#everything else is true
 
name=input("enter your name (or just press enter )")
if name:
        print(f"hello{name}!")

else:
        print("you did not entered you name ")


#in

print("a" in "cat")
print("a" not in "cat")
