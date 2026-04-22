from django.shortcuts import render, get_object_or_404
from .models import Article


def accueil(request):
    articles = Article.objects.all().order_by('-date_publication')
    return render(request, 'blog/accueil.html', {'articles': articles})


def a_propos(request):
    return render(request, 'blog/a_propos.html')


def detail_article(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    return render(request, 'blog/detail.html', {'article': article})
