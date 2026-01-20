from django.urls import path
from . import views

urlpatterns = [
    path('', views.reg_page, name='reg'),
    path('reg/', views.reg_page, name='reg'),
    path('login/', views.login_page, name='login'),
    path('logout/', views.logout_page, name='logout'),
    path('notes/', views.notes_page, name='notes'),
    path('add_note/', views.add_note_page, name='add_note'),
]