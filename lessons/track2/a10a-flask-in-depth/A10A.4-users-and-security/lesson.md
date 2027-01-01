# Users and security

Add accounts to a Flask app: hash passwords, keep the login in a signed session with Flask-Login, protect every form against cross-site request forgery with Flask-WTF, redirect safely after login, and check on every request that people only touch their own data.

## Idea

A login checks a password against a stored hash, then remembers the user between requests. This lesson builds one in Flask, with the libraries most Flask apps use; A15.2 later looks at how logins work in general.

**Passwords are stored as slow hashes.** `generate_password_hash(password)` from Werkzeug (installed with Flask) returns a salted, deliberately slow hash (scrypt by default); `check_password_hash(stored, attempt)` checks an attempt. The password itself is never stored or logged. Give the same message, "Wrong username or password.", for an unknown user and a wrong password, so the login form doesn't tell anyone which usernames exist.

**Flask-Login remembers who is logged in.** After checking the password, `login_user(user)` puts the user's id into Flask's signed session cookie. On each request Flask-Login loads the user through your `user_loader` and makes it available as `current_user`. `@login_required` sends visitors who aren't logged in to the login page, with the page they wanted in `?next=`. `logout_user()` ends it. The session cookie should be `HttpOnly` (JavaScript can't read it; Flask's default), `SameSite=Lax` (not sent on most cross-site requests), and `Secure` in production (HTTPS only).

**CSRF protection.** A page on another site can make a visitor's browser submit a form to your app, and the browser adds your cookie, so the request looks like it came from the logged-in visitor. That's **cross-site request forgery**. `CSRFProtect` from Flask-WTF stops it: every form must carry a hidden `csrf_token` that only your own pages can know, and any POST without a valid one is refused with 400. Every POST form gets `<input type="hidden" name="csrf_token" value="{{ csrf_token() }}">`. Logging out changes state too, so it's a POST with a token, not a link.

**Redirect only to your own pages.** `?next=` comes from the address, so an attacker can send someone a login link with `next=https://evil.example`. Only follow `next` when it's a path on your own site: it starts with one `/`, and not `//` (which browsers read as another host). Refuse a backslash anywhere too, because browsers read `\` as `/`, and any tab or newline, because browsers drop those: `/%09/evil.example` arrives as `/`, a tab, `/evil.example`, and the browser goes to `//evil.example`.

**Authorization on every request.** Being logged in says who someone is, not what they may change. Every route that loads a note must check that it belongs to `current_user`. Answer 404 for someone else's note rather than 403, so ids can't be used to probe what exists.

## How

- `user.password_hash = generate_password_hash(password)`; `check_password_hash(user.password_hash, attempt)`.
- `class User(UserMixin, db.Model)`; `@login_manager.user_loader` returns `db.session.get(User, int(user_id))`.
- `login_manager.login_view = "auth.login"`; `@login_required` on every private route.
- `login_user(user)`, `logout_user()`, `current_user.id`.
- `csrf = CSRFProtect()`, `csrf.init_app(app)`; a hidden `csrf_token` field in every POST form.
- `SESSION_COOKIE_SAMESITE = "Lax"`; `SESSION_COOKIE_SECURE = True` in production.
- Load-then-check: `note = db.get_or_404(Note, id)`; `if note.owner_id != current_user.id: abort(404)`.

## Common mistakes

**Different messages for "no such user" and "wrong password".** They tell an attacker which usernames are worth guessing passwords for.

**Checking ownership in the page but not in the route.** Hiding the Edit button for other people's notes changes nothing: anyone can send the POST directly. The route must check.

**Following `next` blindly.** It turns your login page into a redirect to any site, which makes phishing links look trustworthy.

**Turning CSRF off to make tests pass, and leaving it off.** Switch it off only in `TestingConfig`, and keep one test that checks a POST without a token is refused.

## Key points

- Store slow, salted hashes; give one message for every failed login.
- Flask-Login keeps the user's id in the signed session; `@login_required` guards routes.
- Every POST form carries a CSRF token; logout is a POST.
- Follow `next` only to your own paths.
- Check ownership in every route that loads someone's data; 404 for other people's rows.
