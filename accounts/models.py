from django.conf import settings
from django.db import models

from japanese.languages import LANGUAGES, language_choices


class Profile(models.Model):
    """Per-user settings. `language` is blank until the user picks one,
    which is what triggers the language picker after first login."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    language = models.CharField(
        max_length=5,
        choices=language_choices,
        blank=True
    )

    def __str__(self):
        return f"{self.user} ({self.language or 'no language'})"


def get_profile(user):
    profile, _ = Profile.objects.get_or_create(user=user)
    return profile


def get_language(user):
    """The user's chosen language code, or None if they haven't picked
    one (or picked one that no longer exists)."""
    code = get_profile(user).language
    return code if code in LANGUAGES else None
