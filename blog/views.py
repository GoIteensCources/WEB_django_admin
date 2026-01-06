from django.http import HttpResponse
from django.shortcuts import render
from .models import Article


def detail_article(request, art_id:int):
    article = Article.objects.get(id=art_id)
    return HttpResponse(f"<div>You're looking at the detail {art_id}: <p>{article}</p></div>.")

def index(request):
    articles = Article.objects.all()
    return render(request, 'blog/index.html', context = {'articles': articles})
