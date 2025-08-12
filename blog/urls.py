from django.urls import path
from .views import BlogPostViewSet, BlogDetailView

urlpatterns = [

    path('blogs/', BlogPostViewSet.as_view(), name='blogpost-list'),
    path('blogs/<int:pk>/', BlogDetailView.as_view(), name='blogpost-detail'),

]