from django.urls import path
from .views import RegisterView, LoginView

urlpatterns = [
    path('accounts/', RegisterView.as_view(), name="accounts" ),
    path('login/', LoginView.as_view(), name = 'login'),
]