from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI

from api.routes import agent, evals, health, workflows

app = FastAPI()

app.include_router(health.router)
app.include_router(agent.router)
app.include_router(workflows.router)
app.include_router(evals.router)
