from django.urls import path
from . import views

urlpatterns = [
    path('', views.teacher_create, name='teacher_create'),
    path('list/', views.teacher_list, name='teacher_list'),
    path('update/<int:pk>/', views.teacher_update, name='teacher_update'),
    path('delete/<int:pk>/', views.teacher_delete, name='teacher_delete'),
]
