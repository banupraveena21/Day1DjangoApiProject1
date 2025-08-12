from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from .models import BlogPost
from .serializers import BlogPostSerializer

class BlogPostViewSet(ListCreateAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer


class BlogDetailView(RetrieveUpdateDestroyAPIView): 
    queryset = BlogPost.objects.all() 
    serializer_class = BlogPostSerializer