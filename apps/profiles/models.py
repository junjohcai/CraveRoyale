from django.conf import settings
from django.db import models

class Profile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=150, blank=True)
    bio = models.TextField(blank=True)

    def __str__(self):
        return self.user.username

    def get_avatar(self):
        """Returns the custom avatar URL, data URL, or empty string."""
        if self.bio:
            stripped = self.bio.strip()
            if stripped.startswith(('http://', 'https://', 'data:image/', '/')):
                return stripped
        return ''
