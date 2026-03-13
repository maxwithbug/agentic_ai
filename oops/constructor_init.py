class ChaiOrder:
    def __init__(self, type_, sugar_level):
        self.tea_type = type_
        self.sugar_level = sugar_level 
        
    def summary(self):
        return f"Chai Order: {self.tea_type} with {self.sugar_level} sugar."
    
    
order1 = ChaiOrder("Masala Chai", "Medium")
print(order1.summary())  # Chai Order: Masala Chai with Medium sugar.

order2 = ChaiOrder("Ginger Chai",200)
print(order2.summary())  # Chai Order: Ginger Chai with 200 sugar.

