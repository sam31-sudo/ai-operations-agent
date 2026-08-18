import os

from langgraph.checkpoint.postgres import PostgresSaver

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_URI = f"postgresql://postgres@{DB_HOST}/incident_management"

with PostgresSaver.from_conn_string(DB_URI) as checkpointer:
  print(type(checkpointer))
  checkpointer.setup()
  print("Setup completed")
