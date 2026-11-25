from django.db.models import QuerySet
from django.http import Http404
from django.shortcuts import render
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.status import HTTP_404_NOT_FOUND
from rest_framework.views import APIView
from blog.models import Post
from rest_framework.response import Response
from rest_framework import status, generics
from .permissions import IsAuthorOrReadOnly

from .serializers import PostSerializer


# Create your views here.
class PostList(generics.ListCreateAPIView):
    serializer_class = PostSerializer
    queryset = Post.objects.all()
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['author']
    permission_classes = (IsAuthorOrReadOnly,)
    # def get_queryset(self):
    #     user = self.request.user
    #     return Post.objects.filter(author=user)

class PostDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = (IsAuthorOrReadOnly,)


class UserPostList(generics.ListAPIView):
    serializer_class = PostSerializer
    def get_queryset(self):
        user_id=self.kwargs['id']
        return Post.objects.filter(author=user_id)