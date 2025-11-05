from fastapi import FastAPI, Request
from typing import Dict, List

from httpx import request
from app.utils import list_images
from app.config import Configuration
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from app.forms.forms import ClassificationForm
from app.ml.classification_utils import classify_image

app = FastAPI()
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

@app.get("/info")
def get_info() -> Dict[str, List[str]]:
    """return a dictionary with a list of available images and models available"""
    list_of_images = list_images()
    list_of_models = Configuration.models
    data=   {
        "images": list_of_images,
        "models": list_of_models
    }
    return data

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    """Renders the home page."""
    return templates.TemplateResponse(request, "home.html")


@app.get("/classification")
def create_classify(request: Request):
    return templates.TemplateResponse(
    request, "classification_select.html",
    {"images": list_images(), "models": Configuration.models})

@app.post("/classification") 
async def request_classification(request:Request):
    form = ClassificationForm(request)
    await form.load_data()
    classification_scores = classify_image( model_id=form.model_id,img_id=form.image_id)
    
    if form.is_valid():
        data= form.__dict__
        data['classification_scores']= classification_scores
        return templates.TemplateResponse(
            request, "classification_output.html", {"data": data}
        )