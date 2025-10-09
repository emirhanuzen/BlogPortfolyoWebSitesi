from django.urls import path
from . import views

app_name = 'portfolio'

urlpatterns = [
    path('', views.project_list, name='project_list'),
    path('create/', views.create_project, name='create_project'),
    path('<slug:slug>/', views.project_detail, name='project_detail'),
    path('<slug:slug>/edit/', views.edit_project, name='edit_project'),
] 