from django.core.mail import EmailMessage, send_mail
from django.shortcuts import redirect, render
from concerts.models import Concert
from django.utils import timezone
from .models import FAQ, AboutSection, Schedule
import calendar
from .forms import ContactForm, ContactCategory

# Create your views here.
def home(request):  
    today = timezone.localdate()
    try:
        year = int(request.GET.get('year', today.year))
        month = int(request.GET.get('month', today.month))
    except (ValueError, TypeError):
        year = today.year
        month = today.month
    if month < 1 or month > 12 or year < 1950 or year > 2100:
        year = today.year
        month = today.month
    if month == 1:
        prev_month = 12
        prev_year = year - 1
    else:
        prev_month = month - 1
        prev_year = year
    if month == 12:
        next_month = 1
        next_year = year + 1
    else:
        next_month = month + 1
        next_year = year
    next_concert = Concert.objects.filter(date__gte=today).order_by("date").first()
    schedules = Schedule.objects.filter(date__gte=today)[:5]
    calendar_weeks = make_calendar(year, month)
    return render(request, "pages/home.html", {"next_concert": next_concert, 
                                               "schedules": schedules, 
                                               "calendar": calendar_weeks, 
                                               "prev_year": prev_year, 
                                               "prev_month": prev_month,
                                               "year": year, 
                                               "month": month,
                                               "next_year": next_year,
                                               "next_month": next_month})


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

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            message = form.cleaned_data['message']
            category = form.cleaned_data['category']
            category_label = ContactCategory(category).label
            lines = [
                f"名前: {name}",
                f"メールアドレス: {email}",
                f"お問い合わせの種類: {category_label}",
                ""f"メッセージ: {message}",
            ]
            body = "\n".join(lines)
            EmailMessage(
                subject=f'【{category_label}】お問い合わせ: {name}',
                body=body,
                from_email='hichokai@example.com',
                reply_to=[email],
                to=['hichokai@example.com']
            ).send()
            return redirect('pages:contact_thanks')
    else:
        form = ContactForm()
        
    return render(request, "pages/contact.html", {"form": form})


def contact_thanks(request):
    return render(request, "pages/contact_thanks.html")
