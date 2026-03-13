from pydantic import BaseModel

class User(BaseModel):
    id : int
    name : str
    is_active : bool
    
    
input_data = {'id':101,
              'name':'suman',
              'is_active':True,
              }

User = User(**input_data) #unpack symbol - **
print(User)

