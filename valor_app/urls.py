from django.urls import path
from . import views

urlpatterns = [
    path('test', views.scrape_url, name='scrape')
]