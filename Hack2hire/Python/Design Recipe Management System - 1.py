# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/69f2664c42791c82ab992693/practice?questionId=69f2665342791c82ab992694

from dataclasses import dataclass


@dataclass
class Recipe:
    id: str
    name: str
    ingredients: list
    steps: list


class RecipeManager:
    def __init__(self):
        self.recipes = {}  # id -> Recipe (insertion order == id order)
        self.name_index = {}  # lowercase name -> id
        self.next_id = 1

    def addRecipe(self, name, ingredients, steps):
        key = name.lower()
        if key in self.name_index:
            return ""
        recipe_id = f"recipe{self.next_id}"
        self.next_id += 1
        self.recipes[recipe_id] = Recipe(
            recipe_id, name, list(ingredients), list(steps)
        )
        self.name_index[key] = recipe_id
        return recipe_id

    def getRecipe(self, recipe_id):
        r = self.recipes.get(recipe_id)
        if r is None:
            return []
        return [r.name, ",".join(r.ingredients), ",".join(r.steps)]

    def updateRecipe(self, recipe_id, name, ingredients, steps):
        return self._apply(recipe_id, name, ingredients, steps)

    def deleteRecipe(self, recipe_id):
        r = self.recipes.pop(recipe_id, None)
        if r is None:
            return False
        del self.name_index[r.name.lower()]
        return True

    def _apply(self, recipe_id, name, ingredients, steps):
        r = self.recipes.get(recipe_id)
        if r is None:
            return False
        key = name.lower()
        if self.name_index.get(key, recipe_id) != recipe_id:
            return False
        del self.name_index[r.name.lower()]
        r.name = name
        r.ingredients = list(ingredients)
        r.steps = list(steps)
        self.name_index[key] = recipe_id
        return True
