from django.contrib import admin

from .models import Choice, Comment, CommentVote, Question, Quiz, Result


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 1


class QuestionInline(admin.StackedInline):
    model = Question
    extra = 1


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_by', 'is_published', 'pass_percentage', 'created_at')
    list_filter = ('is_published', 'created_at')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'description', 'created_by__username')


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('prompt', 'quiz', 'order', 'created_at')
    list_filter = ('quiz',)
    search_fields = ('prompt', 'quiz__title')
    inlines = [ChoiceInline]


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'quiz', 'parent', 'created_at')
    list_filter = ('quiz', 'created_at')
    search_fields = ('body', 'user__username', 'quiz__title')


@admin.register(CommentVote)
class CommentVoteAdmin(admin.ModelAdmin):
    list_display = ('user', 'comment', 'vote_type', 'created_at')
    list_filter = ('vote_type', 'created_at')


@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = ('user', 'quiz', 'score', 'total_questions', 'percentage', 'passed')
    list_filter = ('passed', 'quiz')
