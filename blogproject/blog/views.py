from django.shortcuts import render

# Create your views here.
from rest_framework import generics
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import BlogPost
from .serializers import BlogPostSerializer
from django.shortcuts import render

class BlogPostListAPIView(generics.ListAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]

    filterset_fields = ['author__username', 'created_at']
    search_fields = ['title', 'tags']
    ordering_fields = ['created_at', 'title']
    ordering = ['-created_at']


# HTML View
def blog_list_view(request):
    posts = BlogPost.objects.all()
    return render(request, 'blog/blog_list.html', {'posts': posts})
