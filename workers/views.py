from django.shortcuts import render

from django.shortcuts import render
from .models import Worker

def index(request):
   ishchilar = Worker.objects.all()
   return render(request, 'index.html', {'ishchilar': ishchilar})
