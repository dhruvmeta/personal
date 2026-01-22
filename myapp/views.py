from django.shortcuts import render
from rest_framework.views import APIView
from .models import Video
from rest_framework.response import Response
from .serializers import VideoSerializer
from rest_framework.pagination import PageNumberPagination

# Home page
def home(request):
    return render(request, 'home.html')

# Video API
from rest_framework.views import APIView
from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response
from django.db.models import Q
from .models import Video
from .serializers import VideoSerializer

class VideoList(APIView):
    def get(self, request):
        queryset = Video.objects.all().order_by('-uploaded_at')

        search = request.GET.get("search")
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(description__icontains=search)
            )

        paginator = PageNumberPagination()
        paginator.page_size = 9

        page = paginator.paginate_queryset(queryset, request)
        serializer = VideoSerializer(
            page,
            many=True,
            context={'request': request}
        )

        return paginator.get_paginated_response(serializer.data)
