from fastapi import APIRouter

from api.schemas.workflow import ResumeWorkflowRequest, StartWorkflowRequest
from orchestration.services.workflow_service import (
  delete_workflow_run,
  get_workflow_details,
  list_workflows,
  resume_workflow,
  start_workflow,
)

router = APIRouter()

@router.post("/workflows/start")
async def start_new_workflow(request: StartWorkflowRequest):
  return await start_workflow(request.case_id)

@router.post("/workflows/resume")
async def resume_existing_workflow(request: ResumeWorkflowRequest):
  return await resume_workflow(request.thread_id, request.approval_status, request.rejection_reason)

@router.get("/workflows/{thread_id}")
async def get_workflow(thread_id: str):
  return await get_workflow_details(thread_id)

@router.get("/workflows")
async def list_all_workflows_1():
  return await list_workflows()

@router.delete("/workflows/{thread_id}")
async def delete_workflow(thread_id: str):
  return await delete_workflow_run(thread_id)
