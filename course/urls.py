from django.urls import include, path
from django.urls import re_path

from . import views

app_name = "course"

urlpatterns = [
    re_path(r'^$', views.CourseListView.as_view(), name='course_list'),
    re_path(r'^dashboard/$', views.ManageCourseListView.as_view(), name='manage_course_list'),
    re_path(r'^create/$', views.CourseCreateView.as_view(), name='course_create'),
    re_path(r'^(?P<pk>\d+)/edit/$', views.CourseUpdateView.as_view(), name='course_edit'),
    re_path(r'^(?P<pk>\d+)/delete/$', views.CourseDeleteView.as_view(), name='course_delete'),
    re_path(r'^(?P<pk>\d+)/module/$', views.CourseModuleUpdateView.as_view(), name='course_module_update'),
    re_path(r'^module/(?P<module_id>\d+)/content/(?P<model_name>\w+)/create/$', views.ContentCreateUpdateView.as_view(), name='module_content_create'),
    re_path(r'^module/(?P<module_id>\d+)/content/(?P<model_name>\w+)/(?P<id>\d+)/$', views.ContentCreateUpdateView.as_view(), name='module_content_update'),
    re_path(r'^content/(?P<id>\d+)/delete/$', views.ContentDeleteView.as_view(), name='module_content_delete'),
    re_path(r'^module/(?P<module_id>\d+)/$', views.ModuleContentListView.as_view(), name='module_content_list'),
    re_path(r'^module/order/$', views.ModuleOrderView.as_view(), name='module_order'),
    re_path(r'^content/order/$', views.ContentOrderView.as_view(), name='content_order'),
    re_path(r'^classe/(?P<classe>[\w-]+)/$', views.CourseListView.as_view(), name='course_list_classe'),
    re_path(r'^(?P<slug>[\w-]+)/$', views.CourseDetailView.as_view(), name='course_detail'),
    # url(r'^(?P<classe>[\w-]+)/add_review/$', views.add_review, name='add_review'),
    # url(r'^videos$', views.list_videos, name='videos_list'),
    # url(r'^about-company$', TemplateView.as_view(template_name='about.html'), name='about_company'),
]