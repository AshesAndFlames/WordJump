from japanese.languages import LANGUAGES

from .models import get_language


def current_language(request):
    """Expose the logged-in user's study language to every template."""
    if not request.user.is_authenticated:
        return {}
    code = get_language(request.user)
    if code is None:
        return {'current_language': None}
    return {'current_language': {'code': code, **LANGUAGES[code]}}
