from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse, HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render

from .forms import QuizForm, SignUpForm
from .models import Quiz


def quiz_list(request: HttpRequest) -> HttpResponse:
    quizzes = Quiz.objects.filter(is_published=True).select_related('created_by')
    return render(request, 'quiz/quiz_list.html', {'quizzes': quizzes})


def signup(request: HttpRequest) -> HttpResponse:
    if request.user.is_authenticated:
        return redirect('quiz:quiz-list')

    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Your account was created successfully.')
            return redirect('quiz:quiz-list')
    else:
        form = SignUpForm()

    return render(request, 'registration/signup.html', {'form': form})


@login_required
def my_quizzes(request: HttpRequest) -> HttpResponse:
    quizzes = request.user.quizzes.all()
    return render(request, 'quiz/my_quizzes.html', {'quizzes': quizzes})


@login_required
def quiz_create(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST':
        form = QuizForm(request.POST)
        if form.is_valid():
            quiz = form.save(commit=False)
            quiz.created_by = request.user
            quiz.is_published = False
            quiz.save()
            messages.success(
                request,
                'Quiz created. It is saved as unpublished and must be approved by an admin before appearing publicly.',
            )
            return redirect('quiz:my-quizzes')
    else:
        form = QuizForm()

    return render(
        request,
        'quiz/quiz_form.html',
        {
            'form': form,
            'page_title': 'Create Quiz',
            'page_heading': 'Create a quiz draft',
            'submit_label': 'Save Draft',
        },
    )


@login_required
def quiz_update(request: HttpRequest, slug: str) -> HttpResponse:
    quiz = get_object_or_404(Quiz, slug=slug)
    if quiz.created_by_id != request.user.id and not request.user.is_staff:
        return HttpResponseForbidden('You can only edit your own quizzes.')

    if request.method == 'POST':
        form = QuizForm(request.POST, instance=quiz)
        if form.is_valid():
            updated_quiz = form.save(commit=False)
            if not request.user.is_staff:
                updated_quiz.is_published = False
            updated_quiz.save()
            messages.success(
                request,
                'Quiz updated. Admin approval is required before it is visible publicly.'
                if not request.user.is_staff
                else 'Quiz updated successfully.',
            )
            return redirect('quiz:my-quizzes')
    else:
        form = QuizForm(instance=quiz)

    return render(
        request,
        'quiz/quiz_form.html',
        {
            'form': form,
            'quiz': quiz,
            'page_title': 'Edit Quiz',
            'page_heading': 'Edit your quiz',
            'submit_label': 'Save Changes',
        },
    )


@login_required
def quiz_delete(request: HttpRequest, slug: str) -> HttpResponse:
    quiz = get_object_or_404(Quiz, slug=slug)
    if quiz.created_by_id != request.user.id and not request.user.is_staff:
        return HttpResponseForbidden('You can only delete your own quizzes.')

    if request.method == 'POST':
        quiz.delete()
        messages.success(request, 'Quiz deleted successfully.')
        return redirect('quiz:my-quizzes')

    return render(request, 'quiz/quiz_confirm_delete.html', {'quiz': quiz})
