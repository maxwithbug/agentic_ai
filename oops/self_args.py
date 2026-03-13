class Chaicup:
    size = 150 # in ml
    
    def describe(self):  #self refers to the current instance all the  arguments passed to the method after self
        return f"This chai cup holds {self.size} ml of chai."
    
    
cup = Chaicup()
print(cup.describe())  
print(Chaicup.describe(cup))  # calling the method by passing the instance explicitly


cup2 = Chaicup()
cup2.size = 200 
print(cup2.describe())