"""
URL configuration for it_support project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path

    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from .import views
from .views import logout_view


urlpatterns = [
    path('department/', views.department_details, name='department'),
    path('insert-department/', views.insert_department, name='insert-department'),
     path('departments/edit/<int:dept_id>', views.edit_department_view, name='edit_department'),
     path('departments/delete/<int:dept_id>/', views.delete_department, name='delete_department'),
      #path('add-user/', views.add_user, name='add_user'),
       path('user-details/', views.user_details_view, name='user_details'),
       #path('edit-user/', views.edit_user_view, name='edit_user'),
       path('add-it-team/', views.add_it_team, name='add_it_team'),
       path('it-team/', views.it_team_details, name='it_team_details'),
       #path('edit-it-team/<int:id>', views.edit_it_team, name='edit_it_team'),
       path('edit-it-team/<int:id>/', views.edit_it_team, name='edit_it_team'),
       #path('add-complain/', views.add_complain, name='add_complain'),
       #path('comp-type-details/', views.complain_type_details, name='comp-type-details'),
       #path('edit-comp-type/', views.edit_complain_type, name='edit-comp-type'),
       #path('add-comp-desc/',views.add_complain_desc, name='add-comp-desc'),
       #path('edit-comp-desc/',views.edit_complian_desc, name='edit-comp-desc'),
    #path('user-comp-dtls/',views.user_complain_dtls, name='user-comp-dtls'),
    #path('comp-reports/',views.complain_reports, name='comp-reports'),
       path('change-password/',views.change_password, name='change-password'),
       path('admin-login/',views.admin_login, name='admin-login'),
       path('users/', views.user_list, name='user-list'),
    path('add-user/', views.add_user, name='add-user'),
    path('edit-user/<int:id>/', views.edit_user_view, name='edit-user'),
    path('delete-user/<int:id>/', views.delete_user, name='delete-user'),
     path('it-team/delete/<int:id>/', views.delete_it_team, name='delete-it-team'),
      path('it-team/', views.it_team_list, name='it-team-list'),
      path('delete-it-team/<int:id>/', views.delete_it_team, name='delete_it_team'),
      path('comp-type-details/', views.complain_type_details, name='comp-type-details'),
    path('add-complain-type/', views.add_complain_type, name='add-complain-type'),
    path('edit-complain-type/<int:com_id>/', views.edit_complain_type, name='edit-complain-type'),
    path('delete-complain-type/<int:com_id>/', views.delete_complain_type, name='delete-complain-type'),
    path('comp-desc-details/', views.complaint_desc_details, name='complaint-desc-details'),
path('edit-complain-desc/<int:cid>/', views.edit_complaint_desc, name='edit-complain-desc'),
path('delete-complain-desc/<int:cid>/', views.delete_complaint_desc, name='delete-complain-desc'),
path('user-complaints/', views.user_complaint_details, name='user_complaint_details'),
    path('delete-usercomplaint/<int:id>/', views.delete_usercomplaint, name='delete_usercomplaint'),
    
    path('get-employees/', views.get_employees, name='get_employees'),
    path('get-complaint-descriptions/', views.get_complaint_descriptions, name='get_complaint_descriptions'),
    path('add-complaint/', views.add_complaint, name='add_complaint'),
    path('user-reports/', views.complaint_reports, name='user_reports'),
      path('logout/', logout_view, name='logout'),
      path('get-employee-email/', views.get_employee_email, name='get_employee_email'),

         
       




]




    




