class chai:
    pass
class chaiTime:
    pass

print(chai)
print(type(chai))

ginger_tea =  chai()
print(type(ginger_tea))
print(ginger_tea is chai)
print(ginger_tea is type(ginger_tea))
print(type(ginger_tea) is chaiTime)
print(type(ginger_tea) is chai)



# print(chai)                # <class '__main__.chai'>   (the class object)
# print(type(chai))          # <class 'type'>            (chai's type is type)
# print(chai is type)        # False                     (chai is not the same object as the 'type' class)
# print(isinstance(chai, type))  # True                  (chai is an instance of type)

# obj = chai()
# print(type(obj))           # <class '__main__.chai'>   (an instance's type is the class)
# print(isinstance(obj, chai))   # True 