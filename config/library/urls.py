from django.urls import path
from .import views

urlpatterns = [
    path('', views.list_books),
    path('create/', views.create_book),
    path('delete/<int:id>/', views.delete_book),
    path('read/<int:id>/', views.mark_read),
]