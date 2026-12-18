from django.contrib import admin
from .models import Concert, ConcertRecord
from pages.models import Schedule

class ConcertRecordInline(admin.TabularInline):
    model = ConcertRecord
    extra = 2
    autocomplete_fields = ["score"]
    
class ScheduleInline(admin.TabularInline):
    model = Schedule
    extra = 1
    
    
class ConcertAdmin(admin.ModelAdmin):
    inlines = [ConcertRecordInline, ScheduleInline]
    search_fields = ("name", "year")
    
admin.site.register(Concert, ConcertAdmin)
