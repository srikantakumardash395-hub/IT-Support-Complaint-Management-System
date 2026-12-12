# itteam/urls.py
from django.urls import path
from . import views
from itsd.views import  view_complaints,itteam_login, edit_profile, change_passwords

urlpatterns = [
    #path('login/', views.itteam_login, name='itteam-login'),
    #path('view-complaints/', itteam_complaints, name='view_complaints'),
    path('view-complaints/', view_complaints, name='view-complaints'),
     path('itteam-login/', itteam_login, name='itteam-login'),
     
      path('edit-profile/', edit_profile, name='edit-profile'),
      path('changepassword/', change_passwords, name='changepassword'),
      path('logout/', views.itteam_logout, name='itteam-logout'),



]
