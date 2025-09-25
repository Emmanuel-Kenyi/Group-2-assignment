from django.db import models
from django.contrib.auth.models import User

class Club(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    meeting_time = models.CharField(max_length=100)
    logo = models.ImageField(upload_to="club_logos/", blank=True, null=True)
    members = models.ManyToManyField(User, related_name="clubs", blank=True)

    def __str__(self):
        return self.name


class ClubPost(models.Model):
    club = models.ForeignKey(Club, on_delete=models.CASCADE, related_name="posts")
    title = models.CharField(max_length=200)
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.club.name})"


class Poll(models.Model):
    club = models.ForeignKey(Club, on_delete=models.CASCADE, related_name="polls")
    question = models.CharField(max_length=255)

    def __str__(self):
        return self.question


class PollOption(models.Model):
    poll = models.ForeignKey(Poll, on_delete=models.CASCADE, related_name="options")
    text = models.CharField(max_length=200)
    votes = models.ManyToManyField(User, blank=True, related_name="poll_votes")

    def total_votes(self):
        return self.votes.count()

    def __str__(self):
        return f"{self.text} ({self.poll.question})"


class Event(models.Model):
    club = models.ForeignKey(Club, on_delete=models.CASCADE, related_name="events")
    name = models.CharField(max_length=200)
    date = models.DateTimeField()
    description = models.TextField()
    attendees = models.ManyToManyField(User, blank=True, related_name="events")

    def __str__(self):
        return f"{self.name} - {self.date.strftime('%Y-%m-%d')}"
