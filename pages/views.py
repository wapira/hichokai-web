from django.shortcuts import render
from concerts.models import Concert
from django.utils import timezone
from .models import FAQ, AboutSection, Schedule

# Create your views here.
def home(request):  
    next_concert = Concert.objects.filter(date__gte=timezone.localdate()).order_by("date").first()
    schedules = Schedule.objects.filter(date__gte=timezone.localdate())[:5]
    return render(request, "pages/home.html", {"next_concert": next_concert, "schedules": schedules})

def about(request):
    sections = AboutSection.objects.all()
    return render(request, "pages/about.html", {"about_sections": sections})

def welcome(request):
    schedules = Schedule.objects.filter(category=Schedule.Category.WELCOME, date__gte=timezone.localdate())
    faqs = FAQ.objects.all()
    return render(request, "pages/welcome.html", {"schedules": schedules, "faqs": faqs})