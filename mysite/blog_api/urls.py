from django.urls import path
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView

from . import views
from .views import PostList,PostDetail, UserPostList

app_name = 'blog_api'

urlpatterns = [
    path('', PostList.as_view(), name='post_list'),
    path('<int:pk>', PostDetail.as_view(), name='post_detail'),
    path('user/<int:id>/', UserPostList.as_view()),
    path('schema/', SpectacularAPIView.as_view(), name='schema'),
    path('schema/redoc', SpectacularRedocView.as_view(url_name='blog_api:schema'), name='redoc'),
    path('schema/swagger', SpectacularSwaggerView.as_view(url_name='blog_api:schema'), name='swagger')
]