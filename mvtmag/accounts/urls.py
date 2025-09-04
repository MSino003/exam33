
from django.urls import path
from .views import *

urlpatterns = [
    path("register/", register_view, name="register"),
    path("login/",    login_view,    name="login"),
    path("logout/",   logout_view,   name="logout"),
    path("profile/", profile_view, name="profile"),
    path("profile/edit/", profile_edit_view, name="profile_edit"),]

from django.urls import path
from django.contrib.auth import views as auth_views

urlpatterns += [
   
    path("password-reset/", 
         auth_views.PasswordResetView.as_view(
             template_name="password_reset.html",
             email_template_name="password_reset_email.html",
             subject_template_name="password_reset_subject.txt",
             success_url="password-reset/done/"
         ), 
         name="password_reset"),

  
    path("password-reset/password-reset/done/", 
         auth_views.PasswordResetDoneView.as_view(
             template_name="password_reset_done.html"
         ), 
         name="password_reset_done"),

   
    path("reset/<uidb64>/<token>/", 
         auth_views.PasswordResetConfirmView.as_view(
             template_name="password_reset_confirm.html",
             success_url="reset/done/"
         ), 
         name="password_reset_confirm"),

  
    path("reset/<uidb64>/set-password/reset/done/", 
         auth_views.PasswordResetCompleteView.as_view(
             template_name="password_reset_complete.html"
         ), 
         name="password_reset_complete"),
]
