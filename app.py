from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from transformers import T5ForConditionalGeneration
from transformers import T5Tokenizer

import torch
import re

app = FastAPI(title="Text Summarizer")

templates = Jinja2Templates(directory="templates")

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

MODEL_NAME = "google/flan-t5-base"

print("Loading model...")

tokenizer = T5Tokenizer.from_pretrained(MODEL_NAME)

model = T5ForConditionalGeneration.from_pretrained(
    MODEL_NAME
)

print("Model Loaded Successfully")


def clean_text(text):
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def summarize_text(text):

    text = clean_text(text)

    prompt = "Summarize: " + text

    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        truncation=True,
        max_length=512
    )

    summary_ids = model.generate(
        inputs["input_ids"],
        max_length=150,
        min_length=40,
        num_beams=4,
        early_stopping=True
    )

    return tokenizer.decode(
        summary_ids[0],
        skip_special_tokens=True
    )


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "summary": "",
            "input_text": ""
        }
    )


@app.post("/", response_class=HTMLResponse)
async def summarize(
        request: Request,
        text: str = Form(...)
):

    summary = summarize_text(text)

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "summary": summary,
        "input_text": text
    }
)