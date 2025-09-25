from django.contrib import admin
from .models import Club, ClubPost, Poll, PollOption, Event


@admin.register(Club)
class ClubAdmin(admin.ModelAdmin):
    list_display = ("name", "meeting_time", "description")
    search_fields = ("name", "description")
    filter_horizontal = ("members",)


@admin.register(ClubPost)
class ClubPostAdmin(admin.ModelAdmin):
    list_display = ("title", "club", "author", "created_at")
    search_fields = ("title", "content")
    list_filter = ("club", "created_at")


@admin.register(Poll)
class PollAdmin(admin.ModelAdmin):
    list_display = ("question", "club")
    search_fields = ("question",)
    list_filter = ("club",)


@admin.register(PollOption)
class PollOptionAdmin(admin.ModelAdmin):
    list_display = ("text", "poll", "total_votes")
    search_fields = ("text",)
    list_filter = ("poll",)


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("name", "club", "date")
    search_fields = ("name", "description")
    list_filter = ("club", "date")
    filter_horizontal = ("attendees",)
