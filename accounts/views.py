from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme

from japanese.languages import LANGUAGES

from .forms import SignUpForm
from .models import get_profile


def signup(request):
    if request.user.is_authenticated:
        return redirect('flashcards')

    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(
                request,
                user,
                backend='django.contrib.auth.backends.ModelBackend',
            )
            messages.success(
                request, f'Welcome to WordJump, {user.username}!'
            )
            return redirect('choose_language')
    else:
        form = SignUpForm()

    return render(request, 'registration/signup.html', {'form': form})


@login_required
def choose_language(request):
    profile = get_profile(request.user)
    next_url = request.POST.get('next') or request.GET.get('next', '')

    if request.method == 'POST':
        code = request.POST.get('language')
        if code in LANGUAGES:
            profile.language = code
            profile.save(update_fields=['language'])
            messages.success(
                request,
                f"You're now studying {LANGUAGES[code]['name']}."
            )
            if url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                return redirect(next_url)
            return redirect('flashcards')

    return render(request, 'accounts/choose_language.html', {
        'languages': [
            {'code': code, **lang} for code, lang in LANGUAGES.items()
        ],
        'selected': profile.language,
        'next': next_url,
    })
