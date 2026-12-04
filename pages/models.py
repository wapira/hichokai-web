from django.db import models
from concerts.models import Concert

# Create your models here.
class AboutSection(models.Model):
    title = models.CharField("タイトル", max_length=50)
    content = models.TextField("内容")
    position = models.PositiveIntegerField("表示順")
    
    class Meta:
        verbose_name = "飛鳥会について"
        verbose_name_plural = "飛鳥会について"
        ordering = ["position"]
        
    def __str__(self):
        return self.title

class Schedule(models.Model):
    
    class Category(models.TextChoices):
        CONCERT = "演奏会", "演奏会"
        WELCOME = "新歓", "新歓"
        OTHER = "その他", "その他"
            
    name = models.CharField("予定名", max_length=50)
    date = models.DateField("日付")
    start_time = models.TimeField("開始時刻", null=True, blank=True)
    end_time = models.TimeField("終了時刻", null=True, blank=True)
    place = models.CharField("場所", max_length=100, blank=True)
    category = models.CharField("種類", choices=Category, max_length=20, default=Category.OTHER)
    concert = models.ForeignKey(Concert, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="演奏会", related_name="schedules")
    
    class Meta:
        verbose_name = "予定"
        verbose_name_plural = "予定"
        ordering = ["date", "start_time"]
        
    def __str__(self):
        return f"{self.date} {self.name}"
        
class FAQ(models.Model):
    question = models.CharField("質問", max_length=200)
    answer = models.TextField("回答")
    position = models.PositiveIntegerField("表示順")
    
    class Meta:
        verbose_name = "よくある質問"
        verbose_name_plural = "よくある質問"
        ordering = ["position"]
        
    def __str__(self):
        return self.question