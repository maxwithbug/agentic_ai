menu = [
    'milk tea ',
    'Iced leamon tea',
    'ginger tea',
    'sugar free milk tea',
    'masala tea',
    'Iced ginger tea',
]

iced_tea = [tea for tea in menu if 'Iced' in tea]
# iced_tea = [my_tea for tea in menu if 'Iced' in tea].  --- not possible because my_tea is not defined anywhere tea name came from loop 
print(iced_tea)

# set comprehension - this is beat for unique values**** 

favorite_tea =  [
    'milk tea ',
    'Iced leamon tea',
    'ginger tea',
    'sugar free milk tea',
      'milk tea ',
    'Iced leamon tea',
]

unique_tea = {tea for tea in favorite_tea}
print(unique_tea)


# set ex 2 
recipie = {
    'masala chai' : ['milk', 'sugar', 'tea leaves', 'water', 'spices'],
    'ginger tea' : ['milk', 'sugar', 'tea leaves', 'water', 'ginger'],
    'leamon tea' : ['water', 'sugar', 'tea leaves', 'leamon'],  
}

unique_spices = {spice for ingredients in recipie.values() for spice in ingredients}
print(unique_spices)

# dictionary comprehension

# recipie = {
#     'masala chai' : 20 ,
#     'ginger tea' : 50,
#     'leamon tea' : 30,  
# }

# tea_price = {tea: price  for (tea, price) in recipie.items()}
# print(tea_price)

# generator comprehension
price = [ 20, 50, 30, 10, 5 ]
tea_price2 =  sum(item  for item in  price)
print(tea_price2)


def generate_tea_prices():
    recipie = {
        'masala chai' : 20 ,
        'ginger tea' : 50,
        'leamon tea' : 30,  
    }
    for (tea, price) in recipie.items():
        yield f"{tea} : {price}"

