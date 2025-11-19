from django.urls import path

from users import views

urlpatterns =[
    path('create-user/', views.UserCreateView.as_view(), name='create_user'),
    path('created-user/',views.UserTemplate.as_view(), name='user_created_successfully'),
    path('user-login/', views.UserLogin.as_view(), name='user_login'),
    path('user-list/', views.UserListView.as_view(), name='user_list'),
    path('user-details/<int:pk>/', views.UserDetails.as_view(), name='user_details'),
    path('user-update/<int:pk>/', views.UserUpdateView.as_view(), name='user_update'),



]