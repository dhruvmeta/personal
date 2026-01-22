from django.urls import path
from myapp import views
from .views import *


urlpatterns = [
    path('',views.home, name='home'),
    path('videos/', VideoList.as_view(), name='video-list'),
    
]


from django.conf import settings
from django.conf.urls.static import static



# Serve media files
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
