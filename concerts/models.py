from urllib.parse import parse_qs, urlparse

from django.db import models
from scores.models import Score

class Concert(models.Model):
    
    class EventTypes(models.TextChoices):
        REGULAR_CONCERT = "定期演奏会", "定期演奏会"
        MINI_CONCERT = "ミニコンサート", "ミニコンサート"
        WELCOME = "新歓", "新歓"
        NEW_YEAR = "新年演奏会", "新年演奏会"
        REQUEST_EVENT = "依頼演奏", "依頼演奏"
        OTHER = "その他", "その他"
                
    category = models.CharField("種類", choices=EventTypes, max_length=20, default=EventTypes.REGULAR_CONCERT)
    name = models.CharField("演奏会名", max_length=50,)
    date = models.DateField("日付", null=True, blank=True)
    year = models.PositiveIntegerField("年")
    place = models.CharField("場所", max_length=50, blank=True)
    note = models.CharField("備考", max_length=100, blank=True)
    
    def __str__(self):
        if self.date:
            return f"{self.name}/{self.date}"
        else:
            return f"{self.name}/{self.year}"

    class Meta:
        verbose_name = "演奏会"
        verbose_name_plural = "演奏会"
        constraints = [
            models.UniqueConstraint(fields=["name", "date"], name="unique_concert_name_date")
        ]
    
class ConcertRecord(models.Model):
    concert = models.ForeignKey(Concert, on_delete=models.CASCADE, verbose_name="演奏会")
    score = models.ForeignKey(Score, on_delete=models.PROTECT, verbose_name="楽譜")
    number = models.PositiveIntegerField("曲順")
    youtube_url = models.URLField("Youtube動画URL", blank=True)
    note = models.CharField("備考", max_length=100, blank=True)
    
    def __str__(self):
        return f"{self.concert}/{self.score}"
    
    def youtube_embed_url(self):
        if not self.youtube_url:
            return ""
        parsed = urlparse(self.youtube_url)
        
        if parsed.netloc == "youtu.be":
            video_id = parsed.path[1:]  # Remove leading '/'
        elif "youtube.com" in parsed.netloc and parsed.path.startswith("/shorts/"):
            # ショート動画は /shorts/ID の形なので、パスを区切ってIDを取り出す
            video_id = parsed.path.split("/")[2]
        elif "youtube.com" in parsed.netloc:
            video_id = parse_qs(parsed.query).get("v", [None])[0]
        else:
            return ""

        # IDが取れなかったときは埋め込まない
        if not video_id:
            return ""

        return f"https://www.youtube.com/embed/{video_id}"
        
    class Meta:
        verbose_name = "演奏記録"
        verbose_name_plural = "演奏記録"
        ordering = ["number"]