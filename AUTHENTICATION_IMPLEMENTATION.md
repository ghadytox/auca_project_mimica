# AUTHENTICATION_IMPLEMENTATION.md
# Team 1 — Authentication & User Profiles

**Branch:** `feature/auth-gisele`
**Team Members:** Umutoni Gisele (~26949) / Bosco
**Focus:** Authentication, User Profiles, Role-Based Access Control

---

## Overview

The project originally had a **fake login system** using a hardcoded dictionary of only 2 demo users. No real user could sign up or log in. This has been completely replaced with a **real Django authentication system** connected to the Neon PostgreSQL database.

---

## What Was Completed (Part 1)

- [x] Signup saves users to database with hashed password
- [x] Login with email OR student ID
- [x] Logout destroys session properly
- [x] Error messages shown on wrong credentials
- [x] Password strength hint on signup (turns green/red as you type)
- [x] Password visibility toggle (auto-hides after 1 second)
- [x] Password match indicator on re-type field
- [x] Session expires when browser closes
- [x] Password reset URLs configured and console email backend set up
- [ ] Password reset full flow — not yet tested end to end

---

## Files Changed & Why

### 1. `apps/accounts/models.py` *(was empty)*
Created a **custom User model** extending Django's `AbstractUser`:
- Removed `username` — replaced with `email` as the login identifier
- Added `student_id` — students can log in with their registration number
- Added `role` field — values: `student`, `lecturer`, `staff`
- Created a custom `UserManager` to handle user creation without username

```python
class User(AbstractUser):
    username   = None
    email      = models.EmailField(unique=True)
    student_id = models.CharField(max_length=20, unique=True, blank=True, null=True)
    role       = models.CharField(max_length=10, choices=ROLE_CHOICES, default=STUDENT)
    USERNAME_FIELD = 'email'
```

---

### 2. `apps/accounts/forms.py` *(was empty)*
Created two forms:
- `SignupForm` — validates student ID, name, email, password
- `LoginForm` — validates email and password fields

---

### 3. `apps/accounts/views.py` *(was using fake DEMO_USERS dict)*
- `login_view` — replaced fake dict with Django's `authenticate()` and `login()`. Supports login with **email OR student ID**
- `signup_view` — now saves users to the database with a **hashed password**
- `logout_view` — uses Django's real `logout()` to destroy the session
- `forgot_password_view` — connected to Django's built-in password reset system
- `dashboard_view` — now checks `request.user.is_authenticated`

---

### 4. `apps/accounts/backends.py` *(new file)*
Custom authentication backend that allows Django to authenticate users by **email** instead of username.

---

### 5. `apps/accounts/urls.py`
Added Django's built-in password reset URLs:
- `/password-reset/` — request reset
- `/password-reset/done/` — confirmation page
- `/password-reset-confirm/<uidb64>/<token>/` — reset form
- `/password-reset-complete/` — success page

---

### 6. `apps/accounts/templates/accounts/login.html`
- Added Django messages display (red error box for wrong credentials)
- Added `autocomplete="off"` to prevent browser autofill after logout

---

### 7. `apps/accounts/templates/accounts/signup.html`
- Password strength hint that turns green when valid, red when invalid
- Eye icon on password fields — shows password for 1 second then auto-hides
- Password match indicator on re-type field
- "Already have an account? Login" link

---

### 8. `auca_project_mimic/settings/base.py`
```python
AUTH_USER_MODEL = 'accounts.User'
AUTHENTICATION_BACKENDS = ['apps.accounts.backends.EmailBackend']
```

---

### 9. `auca_project_mimic/settings/development.py`
```python
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
SESSION_EXPIRE_AT_BROWSER_CLOSE = True
SESSION_COOKIE_AGE = 3600
```

---

## How to Test

1. Go to `http://127.0.0.1:8000/signup/` and create an account
2. Go to `http://127.0.0.1:8000/login/` and log in with your **email or student ID**
3. You should land on the dashboard
4. Click **Sign out** — you should be redirected to login
5. Try logging in with wrong credentials — a red error message should appear

---

## What Still Needs To Be Done

### Part 2 — User Profile Page
- [ ] Create a `Profile` model with profile picture (Cloudinary field)
- [ ] Build `/profile/` page where user can view their info
- [ ] Allow editing name, email, profile picture
- [ ] Profile picture uploads to Cloudinary

### Part 3 — Role-Based Access Control
- [ ] Create `apps/accounts/decorators.py`
- [ ] Implement `@student_required` decorator
- [ ] Implement `@lecturer_required` decorator
- [ ] Implement `@staff_required` decorator (can access everything)
- [ ] Apply decorators to protected pages

---

## How to Continue This Work

### Step 1 — Switch to this branch
```bash
git checkout feature/auth-gisele
```

### Step 2 — Pull latest changes
```bash
git pull origin feature/auth-gisele
```

### Step 3 — Make your changes, then commit
```bash
git add .
git commit -m "feat: add user profile page"
git push origin feature/auth-gisele
```

### Step 4 — Open a Pull Request on GitHub
1. Go to `https://github.com/ub-victor/auca_project_mimic`
2. Click **"Compare & pull request"**
3. Set base branch to `develop`
4. Fill in the PR description:

```
## Description
Brief summary of changes.

## Type of Change
- [ ] Bug fix
- [ ] New feature

## How Has This Been Tested?
Describe manual tests performed.

## Checklist
- [ ] My code follows the project style guidelines
- [ ] I have performed a self-review
- [ ] My changes generate no new warnings
- [ ] I have updated the documentation
```

---

## Important Notes
- The `AUTH_USER_MODEL` change required a full database reset (DROP SCHEMA on Neon). This is expected when switching from default User to a custom User model.
- The `.env` file is NOT committed — each developer needs their own `.env` with their Neon and Cloudinary credentials.
- The `apps/accounts/migrations/` folder MUST be committed.
