from django.urls import path

from . import views

app_name = 'quiz'

urlpatterns = [
    path('', views.quiz_list, name='quiz-list'),
    path('signup/', views.signup, name='signup'),
    path('my-quizzes/', views.my_quizzes, name='my-quizzes'),
    path('quizzes/create/', views.quiz_create, name='quiz-create'),
    path('quizzes/<slug:slug>/edit/', views.quiz_update, name='quiz-update'),
    path('quizzes/<slug:slug>/delete/', views.quiz_delete, name='quiz-delete'),
]
