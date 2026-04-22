# Django Quiz Site

A Django-based quiz platform built with server-rendered Django templates and Django's built-in authentication.

The project currently includes:

- project and app structure
- quiz-related data models
- admin integration
- user registration, login, and logout
- a styled public landing page
- a user quiz dashboard
- frontend quiz creation for normal users
- an admin approval workflow using unpublished drafts

The next major build phase is the actual quiz-taking flow: quiz detail, answer submission, scoring, results, comments, replies, and voting.

## Current Status

Implemented now:

- Django project scaffold with `config` project and `quiz` app
- SQLite configuration for development
- Models for `Quiz`, `Question`, `Choice`, `Result`, `Comment`, and `CommentVote`
- Django admin registration for quiz content and moderation
- User signup with automatic login
- Django built-in login and logout
- Dedicated signed-out page
- User quiz dashboard
- User quiz create, edit, and delete pages
- Owner-only quiz management permissions
- Admin moderation workflow through unpublished drafts
- Shared template layout and responsive styling

Planned next:

- Quiz detail page
- Quiz answer submission
- Score calculation
- Result saving and result page
- Comment posting and nested replies
- Like and dislike actions on comments
- Automated tests

## Tech Stack

- Python 3.12
- Django 6.0.4
- SQLite
- Django Templates
- Django built-in Auth

## Project Goals

The target product is a realistic quiz platform where users can:

- register and log in
- browse published quizzes
- create their own quiz drafts
- have admin approve quizzes for public visibility
- take quizzes and receive scores
- store quiz results
- participate in quiz discussions
- like or dislike comments

The frontend stays intentionally simple. The priority is Django logic, permissions, and maintainable server-rendered pages.

## Features

### 1. Authentication

The project uses Django's built-in authentication system.

Current auth flows:

- user registration
- user login
- user logout via `POST`
- dedicated signed-out page

Relevant templates:

- `templates/registration/login.html`
- `templates/registration/signup.html`
- `templates/registration/logged_out.html`

### 2. Quiz Data Models

The data layer is already designed for the full quiz workflow.

#### `Quiz`

Represents a quiz created by a user.

Fields:

- `title`
- `slug`
- `description`
- `created_by`
- `is_published`
- `pass_percentage`
- `created_at`
- `updated_at`

Behavior:

- auto-generates a unique slug from the title
- supports publishing and unpublishing
- stores the pass threshold used for score evaluation

#### `Question`

Represents a question inside a quiz.

Fields:

- `quiz`
- `prompt`
- `explanation`
- `order`
- `created_at`
- `updated_at`

Behavior:

- questions are ordered per quiz
- question order is unique within each quiz

#### `Choice`

Represents an answer option for a question.

Fields:

- `question`
- `text`
- `is_correct`
- `order`
- `created_at`
- `updated_at`

Behavior:

- choices are ordered per question
- correctness is stored for future scoring logic

#### `Result`

Represents a user's quiz result.

Fields:

- `quiz`
- `user`
- `score`
- `total_questions`
- `percentage`
- `passed`
- `created_at`
- `updated_at`

Purpose:

- stores the outcome of a quiz attempt
- supports future result history and analytics

#### `Comment`

Represents comments and nested replies on a quiz.

Fields:

- `quiz`
- `user`
- `parent`
- `body`
- `created_at`
- `updated_at`

Behavior:

- top-level comments have `parent = null`
- replies reference another `Comment`
- supports nested discussion threads

#### `CommentVote`

Represents a like or dislike on a comment.

Fields:

- `comment`
- `user`
- `vote_type`
- `created_at`
- `updated_at`

Behavior:

- one vote per user per comment
- supports both `like` and `dislike`

### 3. Frontend Quiz Creation Workflow

Normal authenticated users can now create and manage their own quizzes from the frontend.

Current behavior:

- a logged-in user can create a quiz draft
- a logged-in user can edit their own quiz
- a logged-in user can delete their own quiz
- non-owners cannot edit or delete another user's quiz
- new quizzes are saved with `is_published = False`
- when a normal user edits a quiz, it remains unpublished until admin review
- admin or staff can review and publish quizzes through Django admin
- the public homepage shows only published quizzes

This is the intended realistic moderation model:

- users can contribute content
- admin controls public publishing
- public visitors only see approved quizzes

### 4. Current UI Pages

The frontend uses plain Django templates with a shared layout in `templates/base.html`.

Pages currently available:

- home / quiz list page
- signup page
- login page
- logged-out page
- my quizzes dashboard
- quiz create page
- quiz edit page
- quiz delete confirmation page

UI approach:

- no JavaScript dependency
- no CSS framework dependency
- responsive layout
- logic-first implementation

## Routing

Current routes:

- `/` -> public quiz list page
- `/signup/` -> user registration
- `/my-quizzes/` -> logged-in user's quiz dashboard
- `/quizzes/create/` -> create a quiz draft
- `/quizzes/<slug>/edit/` -> edit an owned quiz
- `/quizzes/<slug>/delete/` -> delete an owned quiz
- `/accounts/login/` -> login page
- `/accounts/logout/` -> logout endpoint handled by Django auth
- `/admin/` -> Django admin

## Project Structure

```text
quizzes/
|-- config/
|   |-- settings.py
|   |-- urls.py
|   |-- asgi.py
|   |-- wsgi.py
|
|-- quiz/
|   |-- admin.py
|   |-- apps.py
|   |-- forms.py
|   |-- models.py
|   |-- urls.py
|   |-- views.py
|   `-- migrations/
|
|-- templates/
|   |-- base.html
|   |-- quiz/
|   |   |-- my_quizzes.html
|   |   |-- quiz_confirm_delete.html
|   |   |-- quiz_form.html
|   |   `-- quiz_list.html
|   `-- registration/
|       |-- logged_out.html
|       |-- login.html
|       `-- signup.html
|
|-- db.sqlite3
|-- manage.py
`-- README.md
```

## Admin Support

The Django admin is configured for:

- `Quiz`
- `Question`
- `Choice`
- `Comment`
- `CommentVote`
- `Result`

This allows staff to:

- create quiz content directly
- review user-created quizzes
- publish approved quizzes
- inspect stored comments, votes, and results

## Setup Instructions

### 1. Go to the project directory

```powershell
cd C:\My\quizzes
```

### 2. Run migrations

```powershell
python manage.py migrate
```

### 3. Create a superuser

```powershell
python manage.py createsuperuser
```

### 4. Start the development server

```powershell
python manage.py runserver
```

### 5. Open the site

- Main site: `http://127.0.0.1:8000/`
- Admin: `http://127.0.0.1:8000/admin/`
- Login: `http://127.0.0.1:8000/accounts/login/`
- Signup: `http://127.0.0.1:8000/signup/`

## How Authentication Works

- signup uses Django's `UserCreationForm`
- after successful registration, the user is logged in automatically
- login and logout use Django's built-in auth views
- logout is submitted with `POST`, which matches Django 6.x behavior
- after logout, the user is shown a dedicated signed-out page

## What Still Needs To Be Built

The schema supports the full application, but these user-facing features are still not implemented yet:

- quiz detail page
- quiz submission form
- answer validation and scoring logic
- result creation and result page
- comment create and reply views
- like and dislike vote views
- tests for quiz flow, moderation flow, and auth behavior

## Suggested Next Development Steps

1. Build a quiz detail page that lists questions and choices.
2. Add a submission form for answering quiz questions.
3. Calculate score and percentage after submit.
4. Save a `Result` object for the logged-in user.
5. Add comment posting and nested reply forms.
6. Add like and dislike vote handling.
7. Add automated tests for models, permissions, scoring, and auth.

## Verification Performed

The project has already been checked with:

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py check
```

Logout behavior was verified:

- logout uses `POST`
- session is cleared correctly
- signed-out page renders successfully

User quiz ownership flow was verified:

- authenticated user can create a quiz draft
- created quiz stays unpublished by default
- owner can edit the quiz
- non-owner receives `403` on edit access
- owner can delete the quiz

## Notes

- database: SQLite is used for local development
- time zone: currently set to `UTC`
- `ALLOWED_HOSTS` is empty for development only
- current focus: structure, auth, moderation-ready quiz creation, and core models

## License

No license file has been added yet.
