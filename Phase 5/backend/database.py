import psycopg2
from dotenv import load_dotenv
import os 

load_dotenv()

def get_connection():

    return psycopg2.connect(
        host="localhost",
        port="5432",
        database="CombinedDB",
        user="DBProject",
        password="Tamark05"
    )