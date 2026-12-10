
from django.conf import settings
from django.db import models

from .languages import language_choices


class Flashcard(models.Model):

    language = models.CharField(
        max_length=5,
        choices=language_choices,
        default='ja'
    )

    foreign_word = models.CharField(
        max_length=100
    )

    translation = models.CharField(
        max_length=255
    )

    part_of_speech = models.CharField(
        max_length=100,
        blank=True
    )

    example_sentence = models.TextField(
        blank=True
    )

    # Valid levels depend on the language -- see languages.py
    # (e.g. 'N5' for Japanese, 'TOP100' for Polish).
    level = models.CharField(
        max_length=10,
        default='N5'
    )

    def __str__(self):
        return f"{self.foreign_word} ({self.language}/{self.level})"

    class Meta:
        ordering = ['language', 'level', 'foreign_word']

        constraints = [
            models.UniqueConstraint(
                fields=['language', 'foreign_word', 'level'],
                name='unique_word_per_language_level'
            )
        ]


class Answer(models.Model):
    """One self-graded answer: a user flipped a card and said
    whether they knew it. Used to bias which cards come up next."""

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='answers'
    )

    flashcard = models.ForeignKey(
        Flashcard,
        on_delete=models.CASCADE,
        related_name='answers'
    )

    was_correct = models.BooleanField()

    answered_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        result = 'correct' if self.was_correct else 'wrong'
        return f"{self.user} - {self.flashcard.foreign_word}: {result}"

    class Meta:
        ordering = ['-answered_at']

        indexes = [
            models.Index(fields=['user', 'flashcard']),
            models.Index(fields=['user', '-answered_at']),
        ]
