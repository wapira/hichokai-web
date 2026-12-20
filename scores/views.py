from django.shortcuts import render, get_object_or_404
from django.db.models import Q, Count
from .models import Score
from concerts.models import ConcertRecord

# Create your views here.
def score_list(request):


    q = request.GET.get("q", "").strip()
    scores = Score.objects.order_by("name_kana").prefetch_related("scorepart_set__instrument").annotate(performance_count=Count("concertrecord"))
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


def score_detail(request, pk):
    score = get_object_or_404(Score, pk=pk)
    concert_records = ConcertRecord.objects.filter(score=score).order_by("-concert__year", "-concert__date")
    video_records = [r for r in concert_records if r.youtube_embed_url()]
    return render(request, "scores/score_detail.html", {"score": score, "concert_records": concert_records, "video_records": video_records})