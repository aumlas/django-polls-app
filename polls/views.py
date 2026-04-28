from django.shortcuts import render
from .models import Member

def members(request):
    mymembers = Member.objects.all().values()
    context = {
        'mymembers': mymembers,
    }
    return render(request, 'index.html', context)

def handler404(request, exception):
    return render(request, '404.html', status=404)
