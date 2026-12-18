from django.shortcuts import render, get_object_or_404
from .models import Concert, ConcertRecord

# Create your views here.
def concert_list(request):
    category = request.GET.get("category", "")
    order = request.GET.get("order", "desc")
    concerts = Concert.objects.all()
    if order == "asc":
        concerts = concerts.order_by("year", "date")
    else:
        concerts = concerts.order_by("-year", "-date")
    if not category:
        concerts = concerts.filter(category__in=[Concert.EventTypes.REGULAR_CONCERT, Concert.EventTypes.MINI_CONCERT, Concert.EventTypes.NEW_YEAR])
    elif category in Concert.EventTypes.values:
        concerts = concerts.filter(category=category)
    return render(request, "concerts/concert_list.html", {"concerts": concerts, "category": category, "categories": Concert.EventTypes.choices, "order": order})


def concert_detail(request, pk):
    concert = get_object_or_404(Concert, pk=pk)
    records = ConcertRecord.objects.filter(concert=concert).order_by("number") 
    return render(request, "concerts/concert_detail.html", {"concert": concert, "records": records})