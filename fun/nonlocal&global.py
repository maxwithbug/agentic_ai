
# nonlocal 
def outer_function():
    x = "local"

    def inner_function():
        nonlocal x
        x = "nonlocal"
        print("Inner:", x)

    inner_function()
