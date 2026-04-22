"""
URL configuration for blog project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin

from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from posts.views import CommentCreateView, PostsListView, PostDetailView, PostCreateView, AboutView, PostUpdateView, PostDeleteView
from users.views import RegisterView, LoginView, LogoutView
urlpatterns = [

    path('admin/', admin.site.urls),
    path("", AboutView.as_view(), name="home"),
    path("posts/", PostsListView.as_view(), name="post_list"),
    path("post/<int:pk>/", PostDetailView.as_view(), name="post_detail"),
    path("post/create/", PostCreateView.as_view(), name="post_create"),
    path("post/<int:id>/edit/", PostUpdateView.as_view(), name="edit_post"),
    path("post/<int:id>/delete/", PostDeleteView.as_view(), name="delete_post"),
    path('post/<int:id>/comment/', CommentCreateView.as_view(), name='create_comment'),

    path("register/", RegisterView.as_view(), name="register"),
    path("login/", LoginView.as_view(), name="login"),
    path("logout/", LogoutView.as_view(), name="logout"),

]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    # path("posts/", PostsListView.as_view(), name="post_list"),
    # path("post/<int:pk>/", PostDetailView.as_view(), name="post_detail"),
    # path("post/create/", PostCreateView.as_view(), name="post_create"),
    # path("users/register/", register_view, name="register"),
    # path("users/login/", login_view, name="login"),
    # path("users/logout/", logout_view, name="logout"),
    # path("post/<int:id>/edit/", edit_post_view, name="edit_post"),
    # path("post/<int:id>/delete/", delete_post_view, name="delete_post"),

    # path("post/<int:id>/comment/", create_comment, name="create_comment"),
    # path("users/<int:pk>/profile/", GetProfileView.as_view(), name="profile"),