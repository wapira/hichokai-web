from django.shortcuts import render
from .models import Score

# Create your views here.
def score_list(request):
    
    scores = Score.objects.order_by("name_kana")
    return render(request, "scores/score_list.html", {"scores": scores})
