from django.shortcuts import render
from concerts.models import Concert
from django.utils import timezone
from .models import FAQ, AboutSection, Schedule
import calendar

# Create your views here.
def home(request):  
    today = timezone.localdate()
    next_concert = Concert.objects.filter(date__gte=today).order_by("date").first()
    schedules = Schedule.objects.filter(date__gte=today)[:5]
    calendar_weeks = make_calendar(today.year, today.month)
    return render(request, "pages/home.html", {"next_concert": next_concert, "schedules": schedules, "calendar": calendar_weeks, "year": today.year, "month": today.month})


def about(request):
    sections = AboutSection.objects.all()
    return render(request, "pages/about.html", {"about_sections": sections})


def welcome(request):
    schedules = Schedule.objects.filter(category=Schedule.Category.WELCOME, date__gte=timezone.localdate())
    faqs = FAQ.objects.all()
    return render(request, "pages/welcome.html", {"schedules": schedules, "faqs": faqs})


def make_calendar(year, month):
    cal = calendar.Calendar(firstweekday=6)
    weeks = cal.monthdatescalendar(year, month)
    start = weeks[0][0]
    end = weeks[-1][-1]
    events = Schedule.objects.filter(date__range=(start, end))
    event_dict = {}

    for event in events:
        event_dict.setdefault(event.date, []).append(event)
    
    calendar_data = []

    for week in weeks:
        week_data = []

        for day in week:
            week_data.append((day, event_dict.get(day, [])))
        calendar_data.append(week_data)
            
    return calendar_data