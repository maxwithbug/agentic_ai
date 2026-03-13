from pydantic import BaseModel , computed_field , Field , field_validator ,modelvalidator
from typing import List ,Dict , Optional
from datetime import datetime

class Persion(BaseModel):
    first_name:str
    last_name:str
    
    
    @field_validator('first_name','last_name')
    def names_must_be_cap(cls,v):
        if not v.istitle():
            raise ValueError('name must be in caps')
        else:
            return v.upper()
            
    
class User(BaseModel):
    email:str
    
    
    @field_validator('email')
    def normalize_email(cls,v):
        return v.lower().strip()


class Product(BaseModel):
    price:float
    
    
    @field_validator('price',mode='before')
    def parse_price(cls,v):
        if isinstance(v,str):
            return float(v.replace('$','').replace(',','.'))
        return v


class dateRange(BaseModel):
    start_date:datetime
    end_date:datetime
    
    
    @modelvalidator(mode='after')
    def validate_date_range(cls,values):
            if values.start_date >= values.end_date:
                raise ValueError('start date must be before end date')
            return values

