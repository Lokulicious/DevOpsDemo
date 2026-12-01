import os
from dotenv import load_dotenv
from pathlib import Path
import psycopg


def setup_env():
    try:
        env_path = Path(__file__).resolve().parent.parent / ".env"
        load_dotenv(dotenv_path=env_path)
        print(".env exists: ", env_path.exists())
    except:
        print("Error occured while getting .env")


def get_records_from_db(query):
    with psycopg.connect(
            host=os.environ["DB_HOST"],
            port=int(os.environ["DB_PORT"]),
            dbname=os.environ["DB_NAME"],
            user=os.environ["DB_USER"],
            password=os.environ["DB_PASSWORD"],
            connect_timeout=10,
    ) as conn:
        with conn.cursor() as cur:

            cur.execute(query)
            return cur.fetchall()



def print_output(records):
    for record in records:
        print(record)



def test_database():
    query = """
            SELECT
                version(),
                current_database(),
                current_user,
                NOW();
    """

    print_output(get_records_from_db(query))

def query_recipe():
    records = get_records_from_db()