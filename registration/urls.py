from django.urls import path
from .views import LoginUser

app_name='registration'
urlpatterns = [
    path('login/', LoginUser.as_view(), name='login'),]