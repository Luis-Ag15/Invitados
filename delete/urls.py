from django.urls import path
from .views import delete_account

urlpatterns = [
    path('', delete_account, name='delete_account'),
]
