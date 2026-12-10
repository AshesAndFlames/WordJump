"""
Languages the app can teach. To add another language, add an entry here,
import a CSV with `python manage.py import_words <file> --language <code>`,
and it will show up on the language picker automatically.
"""

LANGUAGES = {
    'ja': {
        'name': 'Japanese',
        'native_name': '日本語',
        'flag': '🇯🇵',
        'blurb': 'JLPT N5–N3 vocabulary',
        'level_label': 'Choose JLPT Level:',
        'levels': [
            ('N5', 'JLPT N5 - Beginner'),
            ('N4', 'JLPT N4 - Elementary'),
            ('N3', 'JLPT N3 - Intermediate'),
        ],
    },
    'pl': {
        'name': 'Polish',
        'native_name': 'Polski',
        'flag': '🇵🇱',
        'blurb': 'The 500 most common words',
        'level_label': 'Choose word set:',
        'levels': [
            ('TOP100', 'Top 100 words'),
            ('TOP250', 'Words 101–250'),
            ('TOP500', 'Words 251–500'),
        ],
    },
    'es': {
        'name': 'Spanish',
        'native_name': 'Español',
        'flag': '🇪🇸',
        'blurb': 'The 500 most common words',
        'level_label': 'Choose word set:',
        'levels': [
            ('TOP100', 'Top 100 words'),
            ('TOP250', 'Words 101–250'),
            ('TOP500', 'Words 251–500'),
        ],
    },
}


def language_choices():
    return [(code, lang['name']) for code, lang in LANGUAGES.items()]


def level_codes(language_code):
    return [code for code, _ in LANGUAGES[language_code]['levels']]


def default_level(language_code):
    return level_codes(language_code)[0]
