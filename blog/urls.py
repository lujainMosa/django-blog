from django.urls import path

from rest_framework import routers


from .views import CommentViewSet 
from .views import PostViewSet,get_posts
from .views import UserViewSet
from .views import CategoryViewSet

router=routers.DefaultRouter() # Create a router 
router.register(r'posts', PostViewSet)# now we register the PostViewSet with the router, which will automatically generate the URL patterns for the viewset's actions (list, create, retrieve, update, delete) based on the 'posts' prefix.
router.register(r'users', UserViewSet) # Register the UserViewSet with the router
router.register(r'categories', CategoryViewSet) # Register the CategoryViewSet with the router
router.register(r'comments', CommentViewSet) # Register the CommentViewSet with the router
urlpatterns = [
    path('posts/get_post/', get_posts, name='get-post'),
]
urlpatterns += router.urls
