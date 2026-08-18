import os

import psycopg2


def get_connection():
  return psycopg2.connect(
    host=os.getenv("DB_HOST", "localhost"), 
    database="incident_management",
    user="postgres"
  )
