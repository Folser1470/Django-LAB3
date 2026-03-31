from django.http import HttpResponse
from django.shortcuts import render
from .models import Article
# Первое задание: простой текст
def home(request):
    return render(request, 'templates/static_handler.html')

def archive(request):
    return render(request, 'archive.html', {"posts": Article.objects.all()})