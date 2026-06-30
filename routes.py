from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from backend.services.ranking_service import rank_candidates
from backend.services.export_service import export_candidates

router = APIRouter()

templates = Jinja2Templates(directory="templates")


class JobRequest(BaseModel):
    job_description: str


@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@router.post("/rank")
async def rank(request: JobRequest):

    candidates = rank_candidates(request.job_description)

    export_candidates(candidates)

    return candidates


@router.get("/download")
async def download():

    return FileResponse(
        "outputs/ranked_candidates.csv",
        filename="ranked_candidates.csv"
    )