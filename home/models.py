from django.db import models

class Project(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    desc = models.TextField()
    image = models.FileField(upload_to='images')
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Ads"
        verbose_name_plural = "Ads"
        ordering = ['-created_at']

        def __str__(self):
            return self.title
