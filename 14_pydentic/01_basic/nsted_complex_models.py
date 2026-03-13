from pydantic import BaseModel , computed_field , Field , field_validator ,model_validator
from typing import List ,Dict , Optional
from datetime import datetime


class Addess(BaseModel):
    street:str
    city:str
    zip_code:str
    
class User(BaseModel):
    id:int
    name:str
    address:Addess
    
    
    
address = Addess(
    street='123 Main St',
    city='Anytown',
    zip_code='12345'
)


user = User(
    id=1,
    name='John Doe',
    address=address
)

#preferred way to create user object
user_data = {
    'id': 1,
    'name': 'John Doe',
    'address': {
        'street': '123 Main St',
        'city': 'Anytown',
        'zip_code': '12345'
    }
}

user = User(**user_data)
print(user)