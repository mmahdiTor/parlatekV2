from django.contrib import admin
from django.urls import path

from apps.core.api import ContactCreateView, content

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/content/", content),
    path("api/contact/", ContactCreateView.as_view()),
]
