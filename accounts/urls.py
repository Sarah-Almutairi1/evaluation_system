from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('pending/', views.pending_view, name='pending'),
    path('dashboard/', views.evaluator_dashboard, name='evaluator_dashboard'),
]