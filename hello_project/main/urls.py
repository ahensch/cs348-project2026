from django.urls import path
from . import views

urlpatterns = [
    path('', views.member_list, name='member_list'),

    path('members/add/', views.member_add, name='member_add'),
    path('members/<int:pk>/edit/', views.member_edit, name='member_edit'),
    path('members/<int:pk>/delete/', views.member_delete, name='member_delete'),

    path('semesters/', views.semester_list, name='semester_list'),
    path('semesters/add/', views.semester_add, name='semester_add'),
    path('semesters/<int:pk>/edit/', views.semester_edit, name='semester_edit'),
    path('semesters/<int:pk>/delete/', views.semester_delete, name='semester_delete'),

    path('report/', views.roster_report, name='roster_report'),
]