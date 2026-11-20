from django.urls import path
from website_contents.api.views import about_view

urlpatterns = [
    path("about/", about_view.about_page, name="about"),
]