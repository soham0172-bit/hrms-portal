from django.urls import path
from .views import (
    login_view,
    register_view,
    home_view,
    section_view,
    applications_view,
    application_detail_view,
    users_view,
    user_detail_view,
    logout_view
)


urlpatterns = [
    path('', login_view, name='login'),
    path('login/', login_view, name='login'),
    path('register/', register_view, name='register'),
    path('home/', home_view, name='home'),
    path('section/<str:section>/', section_view, name='section'),
    path('applications/', applications_view, name='applications'),
    path('application/<int:id>/', application_detail_view, name='application_detail'),
    path('users/', users_view, name='users'),
    path('user/<int:id>/', user_detail_view, name='user_detail'),
    path('logout/', logout_view, name='logout'),
]
