from django.contrib import admin
from .models import AboutSection, Schedule
# Register your models here.

admin.site.register(AboutSection)

class ScheduleAdmin(admin.ModelAdmin):
    list_display = ("name", "date", "start_time", "end_time", "place", "category", "concert")
    list_filter = ("category",)
    search_fields = ("name", "place")
    autocomplete_fields = ["concert"]
    
admin.site.register(Schedule, ScheduleAdmin)