from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
    path('my-posts/', views.my_posts, name='my_posts'),
    path('post/new/', views.create_post, name='create_post'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    path('editor/approval/', views.editor_approval, name='editor_approval'),
    path('editor/approve/<int:pk>/', views.approve_post, name='approve_post'),
    path('editor/reject/<int:pk>/', views.reject_post, name='reject_post'),
]
