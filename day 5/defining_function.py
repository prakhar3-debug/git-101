"""
defining function - a block of code thath can be reused
"""

# dry priciple

def greet():
    """ print a friendly greeting"""      #it is known as doc string ( IMPORTANT)
    print("hello welcome to your course!!!!!")

greet()
greet()

print(greet())     #<function greet at 0x000001A5E4D7B950> it shows object tell what is greet and where it is indexed

print(greet.__doc__) # it print a doc string 



def say_bye():
    """ saying bye """
    print("see you tommorrow")

say_bye()    