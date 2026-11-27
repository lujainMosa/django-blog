from rest_framework import viewsets
from ..serializers import PostSerializer
from ..models import Post
from rest_framework.decorators import api_view
from rest_framework.response import Response

class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    
@api_view(['GET'])
def get_posts(request):
    try:
       page = int(request.GET.get('page', 1))
       limit = int(request.GET.get('limit', 10))
       start = (page - 1) * limit
       end = start + limit
       posts = Post.objects.all()[start:end]
       serializer = PostSerializer(posts, many=True)
       return Response(
            { "posts": serializer.data,'page': page,'limit': limit }
            )
    except Exception :
        return Response(
            {"error": "unexpected error occurred."}
            , status=400)