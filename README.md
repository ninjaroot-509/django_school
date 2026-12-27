# django_school

## URL compatibility

Django entry point: `manage.py`. The route modules `classroom/urls.py`, `course/dss/api/urls.py`, `course/urls.py` use `django.urls.re_path` for regular expressions.

In a disposable Python 3.12 environment, run:

```sh
python -m pip install "Django>=5.2,<5.3"
python -m unittest discover -s checks -v
```

These isolated checks match sample paths without importing application settings, views or a database. They do not establish that the full application runs on Django 5.2.
