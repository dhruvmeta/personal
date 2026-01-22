from rest_framework import serializers
from .models import Video

class VideoSerializer(serializers.ModelSerializer):
    video = serializers.SerializerMethodField()

    class Meta:
        model = Video
        fields = ['id', 'title', 'description', 'video']

    def get_video(self, obj):
        request = self.context.get('request')
        if obj.video:
            # Make sure this returns full URL
            return request.build_absolute_uri(obj.video.url)
        return None
