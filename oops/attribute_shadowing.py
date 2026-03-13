class  Chai :
    temperature = "Hot"
    strength = "Strong"
    
cutting = Chai()
print(cutting.temperature) # Hot
# cutting.temperature = "Cold"
# print(cutting.temperature) # Cold 

del cutting.temperature
print(cutting.temperature) # Hot