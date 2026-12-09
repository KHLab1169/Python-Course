# Django: urls.py + views.py
from django.http import JsonResponse
from django.urls import path

def shift_detail(request, pk):
    return JsonResponse({"id": pk})

urlpatterns = [path("shifts/<int:pk>/", shift_detail)]

# Flask
from flask import Flask
app = Flask(__name__)

@app.get("/shifts/<int:pk>")
def shift_detail_flask(pk):
    return {"id": pk}

# FastAPI
from fastapi import FastAPI
api = FastAPI()

@api.get("/shifts/{pk}")
async def shift_detail_api(pk: int):
    return {"id": pk}