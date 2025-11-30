from django.urls import path
from .views import *
urlpatterns = [
    path('',home,name='home'),
    path('about/',about,name='about'),
    path('form/',form,name='form'),
    path('delete/<int:id>',delete_data,name='delete'),
    path('update/<int:id>',update,name='update'),
    path('restore/<int:id>',restore,name='restore'),
    path('trash/',trash,name='trash'),
]
