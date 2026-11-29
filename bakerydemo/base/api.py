from wagtail.api.v2.views import BaseAPIViewSet

from .models import Person


class PersonApiViewSet(BaseAPIViewSet):
    model = Person
    name = "persons"

    def get_queryset(self):
        # Only return people that are not in draft
        return super().get_queryset().filter(live=True)
