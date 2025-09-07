from django.db import models

# Create your models here.
class Post(models.Model):
    post_id = models.CharField(max_length=50, unique=True)
    title = models.TextField()
    selftext = models.TextField(blank=True, null=True)
    created_utc = models.DateTimeField(db_index=True)
    subreddit = models.CharField(max_length=100)
    url = models.URLField()
    thumbnail = models.URLField(blank=True, null=True)
    author = models.CharField(max_length=100)
    score = models.IntegerField(default=0)

    class Meta:
        indexes = [
            models.Index(fields=['-created_utc']),
        ]