from django.views.decorators.csrf import csrf_exempt
from posts.models import Post
from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from posts.serializers import PostSerializer
from rest_framework.throttling import AnonRateThrottle


class PostViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Post.objects.all().order_by('-created_utc')
    serializer_class = PostSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['subreddit']
    search_fields = ['title', 'author']  # /api/posts/?search=django
    ordering_fields = ['created_utc'] 

    throttle_classes = [AnonRateThrottle]