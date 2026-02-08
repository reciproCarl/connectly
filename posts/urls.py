from django.urls import path
from .views import UserListCreate, PostListCreate, CommentListCreate, LoginView, PostDetailView

urlpatterns = [
    path('users/', UserListCreate.as_view(), name='user-list-create'),
    path('login/', LoginView.as_view(), name='post-list-create'),
    #path('posts/', PostListCreate.as_view(), name='login-view'),
    path('posts/<int:pk>', PostDetailView.as_view(), name='post-detail-view'),
    path('posts/', PostDetailView.as_view(), name='post-list'),
    path('comments/', CommentListCreate.as_view(), name='comment-list-create'),
]