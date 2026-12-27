"""Exercise URL patterns without importing views or application settings."""
import ast
from pathlib import Path
import unittest

from django.conf import settings
from django.urls import re_path

if not settings.configured:
    settings.configure(USE_I18N=False)


class RouteTests(unittest.TestCase):
    def test_legacy_paths_still_resolve(self):
        examples = {
            'classroom/urls.py': ('Blog/$', 'Blog/'),
            'course/dss/api/urls.py': ('^subjects/$', 'subjects/'),
            'course/urls.py': ('^$', ''),
        }
        for filename, (pattern, path) in examples.items():
            with self.subTest(module=filename):
                module = ast.parse(Path(filename).read_text(encoding="utf-8"))
                patterns = [
                    call.args[0].value for call in ast.walk(module)
                    if isinstance(call, ast.Call)
                    and isinstance(call.func, ast.Name)
                    and call.func.id == "re_path"
                    and isinstance(call.args[0], ast.Constant)
                ]
                self.assertIn(pattern, patterns)
                route = re_path(pattern, lambda request: None)
                self.assertIsNotNone(route.resolve(path))
