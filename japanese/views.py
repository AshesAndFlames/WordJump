
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils.http import urlencode
from django.views.decorators.http import require_POST

from accounts.models import get_language

from .languages import LANGUAGES, default_level, level_codes
from .models import Answer, Flashcard
from .selection import pick_card


@login_required
def flashcards(request):

    language = get_language(request.user)

    # First visit (e.g. right after first login): pick a language.
    if language is None:
        return redirect(
            f"{reverse('choose_language')}?"
            f"{urlencode({'next': request.get_full_path()})}"
        )

    level = request.GET.get('level', '').upper()

    if level not in level_codes(language):
        level = default_level(language)

    cards = Flashcard.objects.filter(
        language=language,
        level=level
    )

    card, card_stats = pick_card(request.user, cards)

    context = {
        'card': card,
        'card_stats': card_stats,
        'language': {'code': language, **LANGUAGES[language]},
        'levels': LANGUAGES[language]['levels'],
        'selected_level': level,
        'page': 'flashcards',
        'total_words': cards.count(),
    }

    return render(
        request,
        'wordjump.html',
        context
    )


@login_required
@require_POST
def record_answer(request):

    card_id = request.POST.get('card_id', '')
    result = request.POST.get('result')

    if not card_id.isdigit() or result not in ('correct', 'wrong'):
        return HttpResponseBadRequest('Invalid answer.')

    card = get_object_or_404(Flashcard, pk=int(card_id))

    Answer.objects.create(
        user=request.user,
        flashcard=card,
        was_correct=(result == 'correct'),
    )

    return redirect(
        f"{reverse('flashcards')}?level={card.level}"
    )
