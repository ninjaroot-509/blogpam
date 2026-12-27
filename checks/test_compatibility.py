import unittest

import django
from django.conf import settings

settings.configure(DEFAULT_CHARSET="utf-8")
django.setup()

import datetime
import json
from dscblog.common import apiRespond


class ResponseTests(unittest.TestCase):
    def test_json_content_type_and_existing_serialization(self):
        response = apiRespond(201, day=datetime.date(2026, 1, 1), at=datetime.time(1, 2, 3))
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response["Content-Type"], "application/json")
        self.assertEqual(json.loads(response.content), {"day": "2026-01-01", "at": 3723})
