from django.db import migrations, models

import japanese.languages


class Migration(migrations.Migration):
    """Generalise flashcards beyond Japanese: jlpt_level -> level,
    plus a language field. Existing rows become language='ja'."""

    dependencies = [
        ('japanese', '0004_answer'),
    ]

    operations = [
        migrations.RemoveConstraint(
            model_name='flashcard',
            name='unique_word_per_jlpt_level',
        ),
        migrations.RenameField(
            model_name='flashcard',
            old_name='jlpt_level',
            new_name='level',
        ),
        migrations.AlterField(
            model_name='flashcard',
            name='level',
            field=models.CharField(default='N5', max_length=10),
        ),
        migrations.AddField(
            model_name='flashcard',
            name='language',
            field=models.CharField(
                choices=japanese.languages.language_choices,
                default='ja',
                max_length=5,
            ),
        ),
        migrations.AlterModelOptions(
            name='flashcard',
            options={'ordering': ['language', 'level', 'foreign_word']},
        ),
        migrations.AddConstraint(
            model_name='flashcard',
            constraint=models.UniqueConstraint(
                fields=('language', 'foreign_word', 'level'),
                name='unique_word_per_language_level',
            ),
        ),
    ]
