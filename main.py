from fastapi import FastAPI
import recipe

app = FastAPI()




@app.get("/")
async def root():
    return {"message": "This is a test"}

@app.get("/recipe")
async def root():
    return recipe.get_recipe_dict(recipe.test_recipe)

@app.get("/tests")
async def root():
    return {"test1": "This is test1",
            "test2": "This is test2"}
