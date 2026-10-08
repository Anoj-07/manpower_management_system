from django.urls import path
from website_contents.api.views import home_view, about_view

urlpatterns = [
    path("home/", home_view.HomeListCreateAPIView.as_view(), name="home-list-create"),
    path(
        "home/<uuid:reference_id>/",
        home_view.HomeDetailAPIView.as_view(),
        name="home-detail",
    ),
    path(
        "about/", about_view.AboutListCreateApiView.as_view(), name="about-list-create"
    ),
    path(
        "about/<uuid:ref_id>/",
        about_view.AboutDetailApiView.as_view(),
        name="about-details",
    ),
]
