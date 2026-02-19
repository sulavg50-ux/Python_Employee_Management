from django.urls import path
from .views import add_emp, home, update_emp, delete_emp

urlpatterns = [
    path('home/', home, name='home'),
    path('add_emp/', add_emp, name='add_emp'),
    path('update/<int:pk>/', update_emp, name='update_emp'),
    path('delete/<int:pk>/', delete_emp, name='delete_emp'),
]
