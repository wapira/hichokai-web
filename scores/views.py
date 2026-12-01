from django.shortcuts import render
from django.db.models import Q
from .models import Score

# Create your views here.
def score_list(request):


    q = request.GET.get("q", "").strip()
    scores = Score.objects.order_by("name_kana")
    q_hira = kata_to_hira(q)
    if q:
        scores = scores.filter(Q(name__icontains=q) |
                               Q(name_kana__icontains=q_hira) |
                               Q(composer__icontains=q))
    return render(request, "scores/score_list.html", {"scores": scores, "q": q})


def kata_to_hira(text):
    hira = ""
    for char in text:
        code = ord(char)
        if 0x30A1 <= code <= 0x30F6:
            hira += chr(code - 0x60)
        else:
            hira += char
    return hira