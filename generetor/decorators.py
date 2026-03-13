# decoration example:
from functools import wraps


def decorate(func):
    @wraps(func)
    def wrapper():
        print("before funtion call")
        func()
        print("after function call")
    return wrapper


@decorate
def greet():
    print("hello from decorator class example")


greet()
print(greet.__name__)  # output: wrapper it is a problem , also meta deta chaged 
# to avoid this we use functools module
# from functools i,mport wraps 
# and use @wraps
# print(greet.__name__)  # output: greet