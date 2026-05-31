from django.urls import path

from .views import EventView, EventDetailView, StatsView

urlpatterns = [
    path("events/", EventView.as_view()),
    path("events/<str:event_id>/", EventDetailView.as_view()),
    path("stats/", StatsView.as_view()),
]