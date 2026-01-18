from django.urls import path
from .views import BlogPostListAPIView, blog_list_view

urlpatterns = [
    path('', blog_list_view, name='home'),
    path('api/posts/', BlogPostListAPIView.as_view(), name='api-posts'),
]
