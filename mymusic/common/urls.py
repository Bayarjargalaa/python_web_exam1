from django.urls import path

from mymusic.common.views import index

urlpatterns = [
    path('', index, name='index'),
]