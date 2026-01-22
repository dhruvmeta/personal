from django.db import models
from django.contrib.auth.models import User
import os
import subprocess
import tempfile




class Hashtag(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return f"#{self.name}"


class Video(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    video = models.FileField(upload_to='videos/')
    hashtags = models.ManyToManyField(
        Hashtag,
        blank=True,
        related_name='videos'
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)

def save(self, *args, **kwargs):
    is_new = self.pk is None
    super().save(*args, **kwargs)

    if is_new and self.video:
        input_path = self.video.path
        dir_name, file_name = os.path.split(input_path)
        name, ext = os.path.splitext(file_name)
        compressed_name = f"{name}_compressed{ext}"
        compressed_path = os.path.join(dir_name, compressed_name)

        # Use a temp file to avoid overwriting prematurely
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as tmp_file:
            tmp_path = tmp_file.name

        command = [
            "ffmpeg",
            "-i", input_path,
            "-vcodec", "libx264",
            "-crf", "23",
            "-preset", "medium",
            "-acodec", "aac",
            "-b:a", "128k",
            "-movflags", "+faststart",
            tmp_path
        ]

        result = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)

        if result.returncode == 0:
            # Replace original video only if compression succeeds
            os.remove(input_path)
            os.rename(tmp_path, compressed_path)
            self.video.name = self.video.name.replace(ext, f"_compressed{ext}")
            super().save(update_fields=["video"])
        else:
            # Compression failed; keep original
            os.remove(tmp_path)
            print("FFmpeg error:", result.stderr.decode())

    def __str__(self):
        return self.title

