from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_evaluation, name='create_evaluation'),
    path('management/dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin/review/<int:pk>/<str:action>/', views.review_evaluation, name='review_evaluation'),
    path('admin/user/<int:pk>/<str:action>/', views.review_user, name='review_user'),
]