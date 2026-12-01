from django.db import models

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
            