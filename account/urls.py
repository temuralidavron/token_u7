from django.urls import path

from account.views import RegisterCustomUser, LoginView

urlpatterns=[
    path('register/', RegisterCustomUser.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
]