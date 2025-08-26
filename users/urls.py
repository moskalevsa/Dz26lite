
from django.urls import path
from users.views import RegistrationView,  user_login, MainView

app_name = 'users'

urlpatterns = [
    path('', MainView.as_view(), name = 'main'),
    path('login/', user_login, name='login'),
    path('registr/', RegistrationView.as_view(), name='registr'),
]