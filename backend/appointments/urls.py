from django.urls import path
from . import views

urlpatterns = [

path('create-slot/',views.create_slot),
path('view-slots/',views.view_slots),
path('book/',views.book_slot)

]