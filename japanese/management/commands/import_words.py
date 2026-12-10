
import csv
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from japanese.languages import LANGUAGES, level_codes
from japanese.models import Flashcard


class Command(BaseCommand):

    help = (
        "Import vocabulary from CSV. Columns: foreign_word, translation, "
        "part_of_speech, example_sentence, and level (or jlpt_level)."
    )

    def add_arguments(self, parser):
        parser.add_argument(
            'csv_file',
            type=str
        )
        parser.add_argument(
            '--language',
            default='ja',
            choices=sorted(LANGUAGES),
            help='Language code of the words (default: ja)',
        )

    @transaction.atomic
    def handle(self, *args, **options):

        file_path = Path(options['csv_file'])
        language = options['language']

        if not file_path.is_file():
            raise CommandError(
                f"File not found: {file_path.resolve()}"
            )

        added = 0
        updated = 0
        skipped = 0

        valid_levels = set(level_codes(language))

        required_columns = {
            'foreign_word',
            'translation',
            'part_of_speech',
            'example_sentence',
        }

        with file_path.open(
            'r',
            encoding='utf-8-sig',
            newline=''
        ) as file:

            reader = csv.DictReader(file)
            columns = set(reader.fieldnames or [])

            if not required_columns.issubset(columns):
                raise CommandError(
                    'CSV is missing required columns.'
                )

            # Older Japanese CSVs call the column `jlpt_level`.
            level_column = 'level' if 'level' in columns else 'jlpt_level'

            if level_column not in columns:
                raise CommandError(
                    'CSV needs a `level` (or `jlpt_level`) column.'
                )

            for row in reader:

                word = (
                    row.get('foreign_word') or ''
                ).strip()

                translation = (
                    row.get('translation') or ''
                ).strip()

                level = (
                    row.get(level_column) or ''
                ).strip().upper()

                if not word or not translation:
                    skipped += 1
                    continue

                if level not in valid_levels:
                    raise CommandError(
                        f"Invalid level '{level}' for {word}. "
                        f"Expected one of: {', '.join(sorted(valid_levels))}"
                    )

                defaults = {
                    'translation': translation,
                    'part_of_speech': (
                        row.get('part_of_speech') or ''
                    ).strip(),
                    'example_sentence': (
                        row.get('example_sentence') or ''
                    ).strip(),
                }

                _, created = Flashcard.objects.update_or_create(
                    language=language,
                    foreign_word=word,
                    level=level,
                    defaults=defaults,
                )

                if created:
                    added += 1
                else:
                    updated += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Import complete ({LANGUAGES[language]["name"]})!\n'
                f'Added: {added}\n'
                f'Updated: {updated}\n'
                f'Skipped: {skipped}'
            )
        )
