from django.urls import path
from . import views

urlpatterns = [
    path('posts', views.create_post, name='create_post'),
    path('posts/', views.get_all_posts, name='get_all_posts'),
    path('posts/<int:post_id>', views.get_post, name='get_post'),
    path('posts/<int:post_id>', views.update_post, name='update_post'),
    path('posts/<int:post_id>', views.delete_post, name='delete_post'),
]