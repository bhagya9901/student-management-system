from django.urls import path
from . import views

urlpatterns = [
   path('',views.display_student_view, name='home'),
   path('create_student/',views.create_student_view, name='create'),
   path('update_student/<int:student_id>/', views.update_student_view, name='update'),
   path('delete_student/<int:student_id>/', views.delete_student_view, name='delete'),


]