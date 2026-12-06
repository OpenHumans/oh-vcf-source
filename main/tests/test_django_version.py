import django
from django.test import SimpleTestCase


class DjangoVersionTestCase(SimpleTestCase):
    def test_django_has_multipart_upload_fix(self):
        """
        Django 2.2.28 fixes CVE-2022-23833, where a crafted multipart upload
        sends the request parser into an infinite loop.
        """
        self.assertGreaterEqual(django.VERSION[:3], (2, 2, 28))
