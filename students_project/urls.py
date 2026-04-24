from django.contrib import admin
from django.urls import path
from students_app import views

urlpatterns = [

    path('admin/', admin.site.urls),

    path('', views.login_page, name='login'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('add/', views.add_student, name='add_student'),

    path('edit/<int:id>/',
         views.edit_student,
         name='edit_student'),

    path('delete/<int:id>/',
         views.delete_student,
         name='delete_student'),

    path('logout/',
         views.logout_page,
         name='logout'),
]