from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_subscription, name='add_subscription'),
    path('delete/<int:id>/', views.delete_subscription, name='delete_subscription'),
    path('edit/<int:id>/', views.edit_subscription, name='edit_subscription'),
]