
from django.contrib import admin
from django.urls import path,include
from django.contrib.auth import views as auth_views
from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path('admin/', admin.site.urls),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('api-auth/', include('rest_framework.urls')),
    path('api/token/', obtain_auth_token, name='api_token_auth'),  # login uchun

    path('api/v1/',include([
        path('cofe/',include('cofe.urls')),
        path('account/',include('account.urls')),
    ]))
]
