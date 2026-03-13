from pydantic import BaseModel , computed_field , Field , field_validator ,modelvalidator
from typing import List ,Dict , Optional , Union
from datetime import datetime


class Address(BaseModel):
    street:str
    city:str
    zip_code:str
    
class Company(BaseModel):
    name:str
    address: Optional[Address] = None
    
class Employee(BaseModel):
    id:int
    name:str
    company: Optional[Company] = None
    
class TextContent(BaseModel):
    type:str = 'text'
    text:str

class ImageContent(BaseModel):
    type:str = 'image'
    url:str
    alt_text: Optional[str] = None
    
class Article(BaseModel):
    title:str
    sections:List[Union[TextContent,ImageContent]]

class Country(BaseModel):
    name:str
    population:int
    capital:str
    languages:List[str]

class State(BaseModel):
    name:str
    population:int
    capital:str
    languages:List[str]
    country:Country

class City(BaseModel):
    name:str
    population:int
    state:State
    
class Address(BaseModel):
    street:str
    city:City
    zip_code:str
    country:Country

class Organization(BaseModel):
    name:str
    head_quater:Address
    branches:List[Address] = []