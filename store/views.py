from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .event_store import append_event, get_event, index, get_stats

# Create your views here.
class EventView(APIView):

    def post(self, request):

        event = append_event(request.data)

        return Response(
            event,
            status=status.HTTP_201_CREATED
        )


class EventDetailView(APIView):

    def get(self, request, event_id):

        event = get_event(event_id)

        if not event:

            return Response(
                {"error": "Event not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        return Response(event)

class StatsView(APIView):

    def get(self, request):

        stats = get_stats()

        return Response(stats)