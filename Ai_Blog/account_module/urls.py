from django.urls import path
from .  import views

app_name = 'account'


urlpatterns = [
    path('register/', views.RegisterView.as_view(), name='register_page'),
    path('login/', views.LoginView.as_view(), name='login_page'),
    path('forget-pass', views.ForgetPasswordView.as_view(), name='forget_password_page'),
    path('logout/', views.logout_view, name='logout_page'),
path('profile/', views.ProfileView.as_view(), name='profile_page'),
    path('profile/edit/', views.ProfileEditView.as_view(), name='profile_edit_page'),
]