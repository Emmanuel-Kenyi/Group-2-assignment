from django.urls import path
from . import views

urlpatterns = [
    path("", views.club_list, name="club_list"),
    path("<int:club_id>/", views.club_detail, name="club_detail"),
    path("<int:club_id>/toggle-membership/", views.toggle_membership, name="toggle_membership"),
    path("polls/<int:poll_id>/vote/", views.vote_poll, name="vote_poll"),
    path("events/<int:event_id>/rsvp/", views.rsvp_event, name="rsvp_event"),
]
