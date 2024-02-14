from django.urls import path
from .views import scrape_url

urlpatterns = [
    path('scrape', scrape_url, name='scrape')
]