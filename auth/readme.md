# Auth System

## How to run

1. You need to create the database, you can do it by

```bash
docker-compose up -d
```

2. It's recommended that you use a Python environment

- Create the environment
```bash
python -m venv venv
```

- Activate the environment
    - In windows
    ```bash
    venv\Scripts\activate
    ```
    - In linux
    ```bash
    source venv/bin/activate
    ```

3. Install the requirements
```bash
pip install -r requirements.txt
```

4. Change the settings

- Create a new .env file
- Check the .env.example to check the configurations available

You really need to change the `database_url` to point yo your database

5. Run the application

```bash
uvicorn app.main:app --reload --port 8000
```

> You should be in root folder (above the app folder)

6. Check the browser

- Open the browser and go to http://127.0.0.1:8000/docs you should be able to see the swagger

## Features implemented

### Core Authentication Features
#### User Registration
- [] Secure sign-up form (email + password).
- [] Password strength validation.
- [] Unique email enforcement.
#### User Login
- [x] Username/email and password form.
- [x] Secure password verification (e.g., using bcrypt or Argon2).
- [x] Set secure, HTTP-only session cookie on successful login.
#### Session Management via Cookies
- [x] Use server-side sessions (e.g., stored in a database or in-memory store like Redis).
- [x] Issue a session ID stored in a secure, HTTP-only, SameSite=Lax (or Strict) cookie.
- [x] Automatic cookie expiration (via session TTL or max-age).
#### User Logout
- [x] Clear server-side session data.
- [x] Expire or delete the session cookie on the client.
#### “Remember Me” (Optional Persistent Login)
- [] Optional long-lived cookie with a secure token.
- [] Separate from the main session cookie.
- [] Token rotation and revocation support.
#### Session Expiry & Timeout
- [] Inactivity-based session timeout.
- [] Absolute session lifetime limit.
#### Brute-Force Protection
- [] Rate limiting on login attempts (e.g., 5 attempts per IP/email in 15 minutes).
- [] Temporary lockout or CAPTCHA after repeated failures.
#### Secure Cookie Attributes
- [x] HttpOnly: Prevents XSS-based cookie theft.
- [x] Secure: Sent only over HTTPS.
- [x] SameSite=Lax or Strict: Mitigates CSRF (though CSRF protection may still be needed—see below).
## Security & Integrity Features
#### CSRF Protection
- [] Even without authorization, state-changing actions (like logout or password change) should be CSRF-protected.
- [] Use synchronizer token pattern or SameSite cookies + origin validation.
#### Password Hashing
- [x] Store passwords using strong, salted hashing (e.g., bcrypt, scrypt, Argon2).
#### Email Verification (Optional but Recommended)
- [] Confirm user owns the email during registration.
- [] Prevents fake or typo accounts.
#### Password Reset Flow
- [] “Forgot password” functionality.
- [] Time-limited, single-use reset tokens sent via email.
- [] Invalidate token after use or expiry.
#### Session Revocation
- [] Ability to log out all sessions (e.g., on password change or suspicion of compromise).
#### Secure Headers
- [] Enforce HTTPS (HSTS).
- [] Content Security Policy (CSP) to reduce XSS risk.
## Operational & UX Features
#### Login Status Detection
- [] Middleware or helper to check if user is authenticated (based on session cookie).
- [] Redirect unauthenticated users to login page.
#### Graceful Redirect After Login
- [] Remember the original requested URL and redirect after successful login.
#### Account Lockout Notifications
- [] Notify user of suspicious activity (e.g., too many failed logins).
#### Session Activity Monitoring (Basic)
- [] Log session creation (IP, user agent, timestamp) for audit/debugging.
#### Cookie Refresh (Optional)
- [] Extend session cookie lifetime on active use (sliding expiration).
#### Logout from All Devices
- [] Option for user to invalidate all active sessions (clears all server-side session records for that user).

## Contributing
