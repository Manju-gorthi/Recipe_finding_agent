from pydantic import BaseModel

class Recipe(BaseModel):
    name:str
    Ingredients: str
    recipe: str
