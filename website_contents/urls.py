from django.urls import path
from website_contents.api.views import home_view 

urlpatterns = [
    path('home/', home_view.HomeListCreateAPIView.as_view(), name='home-list-create'),
    path('home/<uuid:reference_id>/', home_view.HomeDetailAPIView.as_view(), name='home-detail'),
]