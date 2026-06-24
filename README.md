# Text Summarizer App

A web-based Text Summarization application built using FastAPI, Transformers, and PyTorch.

## Features

* Summarizes long paragraphs into concise text
* FastAPI backend
* Clean and responsive user interface
* Transformer-based NLP model

## Technologies Used

* Python
* FastAPI
* PyTorch
* Hugging Face Transformers
* HTML
* CSS

## Installation

```bash
git clone https://github.com/maheetailor/Text-Summarizer-App.git

cd Text-Summarizer-App

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt

uvicorn app:app --reload
```

Open your browser and visit:

http://127.0.0.1:8000

## Project Structure

```
Text-Summarizer-App/
│
├── app.py
├── requirements.txt
├── .gitignore
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
```

## Author

Mahee Tailor
