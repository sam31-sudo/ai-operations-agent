
from fastapi import APIRouter

from agent.runtime import run_agent_execution_debug
from api.schemas.agent import AgentRequest

router = APIRouter()

@router.post("/agent/run")
async def run_agent(request: AgentRequest):
  query = request.query
  result = await run_agent_execution_debug(query)
  return result
