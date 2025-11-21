def name():
    Abel = "How are you?"
    print(Abel)

# Nothing will be printed. Because we didn't call the function.


def num(x, y):
    value = x*y
    print(value)


product = num(3, 2)
print(f"{product} \n is the answer")

# Since we don't have return statement the result will be 6 then None & finally is the answer will be printed.


def color(a, b):
    choice = "My favorite colors are " + a + " and" + b + "."
    print("Your favorite colors: ")
    return choice


my_colors = color("Black", "Red")
print(my_colors)


# Now by using return statement we will have the result.
