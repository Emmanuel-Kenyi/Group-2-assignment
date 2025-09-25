from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Club, ClubPost, Poll, PollOption, Event

@login_required
def toggle_membership(request, club_id):
    club = get_object_or_404(Club, id=club_id)
    if request.user in club.members.all():
        club.members.remove(request.user)
    else:
        club.members.add(request.user)
    return redirect("club_detail", club_id=club.id)


@login_required
def club_detail(request, club_id):
    club = get_object_or_404(Club, id=club_id)
    posts = club.posts.all()
    polls = club.polls.all()
    events = club.events.order_by("date")
    return render(request, "clubs/club_detail.html", {
        "club": club,
        "posts": posts,
        "polls": polls,
        "events": events,
    })


@login_required
def vote_poll(request, poll_id):
    poll = get_object_or_404(Poll, id=poll_id)
    option_id = request.POST.get("option")
    if option_id:
        option = get_object_or_404(PollOption, id=option_id, poll=poll)
        option.votes.add(request.user)
    return redirect("club_detail", club_id=poll.club.id)


@login_required
def rsvp_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    if request.user in event.attendees.all():
        event.attendees.remove(request.user)
    else:
        event.attendees.add(request.user)
    return redirect("club_detail", club_id=event.club.id)

@login_required
def club_list(request):
    clubs = Club.objects.all()
    return render(request, "clubs/club_list.html", {"clubs": clubs})
