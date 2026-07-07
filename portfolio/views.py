from django.shortcuts import render

from .content import PORTFOLIO


def home(request):
    return render(request, 'portfolio/home.html', PORTFOLIO)
