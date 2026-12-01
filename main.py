from fastapi import FastAPI
import recipe
from tools import database

app = FastAPI()



def main():
    database.setup_env()
    database.print_output(
        database.get_records_from_db("SELECT * FROM recipe;")
    )

    records = database.get_records_from_db("""
        SELECT
            r.id,
            r.name,
            c.name AS category,
            r.instructions
        FROM recipe r
        JOIN category c ON r.category_id = c.id
        WHERE r.name = 'Beef Rice Noodles';
    """)

    print("Type:", type(records))
    print("Number of records:", len(records))
    print("Records:", records)

    database.print_output(records)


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



main()