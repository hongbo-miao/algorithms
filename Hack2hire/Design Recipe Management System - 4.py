# https://www.hack2hire.com/question-bank/companies/anthropic/coding-questions/69f2664c42791c82ab992693/practice?questionId=69f2676842791c82ab99269b

from dataclasses import dataclass, field


@dataclass
class Recipe:
    id: str
    name: str
    ingredients: list
    steps: list
    # Creates a fresh, isolated list for each new Recipe instance. Avoids shared mutable state across instances
    # (name, ingredients, steps, editor); version = index + 1
    history: list = field(default_factory=list)  # NEW


class RecipeManager:
    def __init__(self):
        self.recipes = {}  # id -> Recipe (insertion order == id order)
        self.name_index = {}  # lowercase name -> id
        self.users = set()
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
        return self._apply(recipe_id, name, ingredients, steps, "system")

    def deleteRecipe(self, recipe_id):
        r = self.recipes.pop(recipe_id, None)
        if r is None:
            return False
        del self.name_index[r.name.lower()]
        return True

    def searchRecipesByIngredient(self, ingredient):
        target = ingredient.lower()
        matches = [
            r
            for r in self.recipes.values()
            if any(i.lower() == target for i in r.ingredients)
        ]
        matches.sort(key=lambda r: len(r.ingredients))  # stable: ties stay in id order
        return [r.id for r in matches]

    def listRecipes(self, sort_by):
        all_recipes = list(self.recipes.values())
        if sort_by == "ingredient_count":
            all_recipes.sort(key=lambda r: len(r.ingredients))
        else:
            all_recipes.sort(key=lambda r: r.name)
        return [r.id for r in all_recipes]

    def addUser(self, user_id):
        if user_id in self.users:
            return False
        self.users.add(user_id)
        return True

    def editRecipe(self, user_id, recipe_id, new_name, new_ingredients, new_steps):
        if user_id not in self.users:
            return False
        return self._apply(recipe_id, new_name, new_ingredients, new_steps, user_id)

    def versionRecipe(self, recipe_id):  # NEW
        r = self.recipes.get(recipe_id)
        if r is None:
            return []
        return [
            f"{v}:{name}:{','.join(ingredients)}:{','.join(steps)}:{editor}"
            # start=1 so v is the 1-indexed version number, not the 0-based list index
            for v, (name, ingredients, steps, editor) in enumerate(r.history, 1)
        ]

    def rollbackRecipe(self, recipe_id, version):  # NEW
        r = self.recipes.get(recipe_id)
        if r is None or not 1 <= version <= len(r.history):
            return False
        name, ingredients, steps, _ = r.history[version - 1]
        return self._apply(recipe_id, name, ingredients, steps, "rollback")

    def _apply(self, recipe_id, name, ingredients, steps, editor):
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
        r.history.append((r.name, r.ingredients, r.steps, editor))  # NEW
        return True
