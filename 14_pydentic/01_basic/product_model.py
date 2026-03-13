from pydantic import BaseModel 

class Product(BaseModel):
    id : int
    name : str
    price : float
    in_stock : bool = True


product_one = Product(id=1 ,name = 'laptop' , price = 90.000 , in_stock = False ) 
product_tow = Product(id=2 , name='mouse', price=30.499 ,)
# product_three = Product(name = 'keyboard')

print(product_one)
    
    