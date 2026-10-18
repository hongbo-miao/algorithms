# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/69f2664c42791c82ab992693/practice?questionId=69f2665342791c82ab992694

from dataclasses import dataclass


@dataclass
class Recipe:
    name: str
    ingredients: list
    steps: list


class RecipeManager:
    def __init__(self):
        self.recipe_dict = {}  # id -> Recipe
        self.name_dict = {}  # lowercase name -> id
        self.next_id = 1

    def addRecipe(self, name, ingredients, steps):
        lower_name = name.lower()
        if lower_name in self.name_dict:
            return ""

        recipe_id = f"recipe{self.next_id}"
        self.next_id += 1

        self.recipe_dict[recipe_id] = Recipe(name, list(ingredients), list(steps))
        self.name_dict[lower_name] = recipe_id
        return recipe_id

    def getRecipe(self, recipe_id):
        r = self.recipe_dict.get(recipe_id)
        if r is None:
            return []
        return [r.name, ",".join(r.ingredients), ",".join(r.steps)]

    def updateRecipe(self, recipe_id, name, ingredients, steps):
        r = self.recipe_dict.get(recipe_id)
        if r is None:
            return False

        lower_name = name.lower()
        if self.name_dict.get(lower_name, recipe_id) != recipe_id:
            return False

        del self.name_dict[r.name.lower()]
        self.name_dict[lower_name] = recipe_id
        self.recipe_dict[recipe_id] = Recipe(name, list(ingredients), list(steps))
        return True

    def deleteRecipe(self, recipe_id):
        r = self.recipe_dict.pop(recipe_id, None)
        if r is None:
            return False
        del self.name_dict[r.name.lower()]
        return True
