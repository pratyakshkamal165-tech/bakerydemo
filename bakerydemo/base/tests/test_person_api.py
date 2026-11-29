from django.test import TestCase

from bakerydemo.base.models import Person


class PersonApiTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.person = Person.objects.create(
            first_name="Olivia", last_name="Ava", job_title="Director"
        )
        cls.draft_person = Person.objects.create(
            first_name="Muddy", last_name="Waters", job_title="Baker", live=False
        )

    def test_listing_excludes_draft_people(self):
        response = self.client.get("/api/v2/persons/")

        self.assertEqual(response.status_code, 200)
        ids = [item["id"] for item in response.json()["items"]]
        self.assertEqual(ids, [self.person.pk])

    def test_draft_person_is_not_found(self):
        response = self.client.get(f"/api/v2/persons/{self.draft_person.pk}/")

        self.assertEqual(response.status_code, 404)
