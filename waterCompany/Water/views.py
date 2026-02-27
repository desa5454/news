from django.shortcuts import render
from .models import water,news
# Create your views here.
def home(request):
    bottle=water.objects.all()
    return render(request,'home.html',{'water':bottle})

def news_detail(request,id):
    all=news.objects.get(id=id) 

    return render(request,'news_detail.html',{'paper':all})
