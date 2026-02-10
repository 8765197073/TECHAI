# TeachAI Student Authentication System

## Overview

TeachAI is a comprehensive student authentication and profile management system with:
- **Dual OTP Delivery**: Email + SMS verification
- **Flexible Login**: Email or phone number credentials
- **Smart Registration**: Resume registration for unverified accounts
- **Student Profiles**: Full CRUD operations with editable fields
- **Secure Sessions**: 7-day persistent secure cookies
- **Development & Testing**: Demo mode with auto-fill capabilities

## Features

### Authentication Flow

#### Registration (6-Digit OTP)
1. User fills registration form: name, email, password, age, learning level, phone, interests
2. System validates all fields with detailed error messages
3. Creates user record, student profile, and interests list
4. Generates 6-digit OTP
5. Sends via email and SMS (dual delivery)
6. User verifies OTP on landing page
7. Account marked verified, session created, redirects to dashboard

#### Login (4-Digit OTP)
1. User enters email/phone and password
2. System validates credentials
3. Generates 4-digit OTP
4. Sends via email and SMS (dual delivery)
5. User verifies OTP
6. Session created, redirects to dashboard

#### Resume Registration
- If user tries to register with same email/phone and unverified account exists
- System updates user record
- Regenerates and resends OTP
- Returns toast notification: "Verification code re-sent"
- Shows "We've re-sent" banner on verification page

### SMS Delivery Modes

#### Demo Mode (Default)
- OTP codes printed to console/terminal
- Perfect for development and testing
- No Twilio account needed
- Enabled by default: `TWILIO_ENABLED=False`

#### Production Mode (Real Twilio)
- Sends real SMS via Twilio API
- Requires Twilio account and credentials
- Environment variable controlled: `TWILIO_ENABLED=True`

## Setup Instructions

### 1. Prerequisites
```bash
pip install flask python-dotenv twilio
```

### 2. Configuration

#### Option A: Demo Mode (Development)
Demo mode is pre-configured. OTP codes appear in console:
```
✅ SMS prepared for ***-***-7890 (demo mode)
📱 OTP Code: 123456
```

No additional setup needed. Just run the application.

#### Option B: Real Twilio SMS (Production)

1. **Create Twilio Account**
   - Visit https://www.twilio.com/console
   - Sign up for free trial ($15 free credit)
   - Navigate to "Phone Numbers" → "Manage"
   - Get your Twilio phone number (e.g., +1415-555-2671)

2. **Get Credentials**
   - From Twilio Console, copy:
     - Account SID
     - Auth Token
     - Your Twilio phone number

3. **Configure Environment**
   
   Create or edit `.env` file in project root:
   ```env
   TWILIO_ENABLED=True
   TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
   TWILIO_AUTH_TOKEN=your_auth_token_here
   TWILIO_PHONE_NUMBER=+14155552671
   FLASK_ENV=production
   ```

4. **Run Application**
   ```bash
   python app.py
   ```

   On first registration/login with phone number:
   ```
   ✅ SMS sent successfully to ***-***-7890
   📱 Twilio Message SID: SMxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
   ```

### 3. Environment Variables Reference

| Variable | Value | Required | Default |
|----------|-------|----------|---------|
| TWILIO_ENABLED | true/false | No | false |
| TWILIO_ACCOUNT_SID | From Twilio | Only if enabled | None |
| TWILIO_AUTH_TOKEN | From Twilio | Only if enabled | None |
| TWILIO_PHONE_NUMBER | +1234567890 | Only if enabled | None |
| FLASK_ENV | development/production | No | development |

## Development & Testing

### Demo Mode URL Parameters

#### Auto-fill OTP (Verification Pages)
```
http://localhost:5000/verify-otp?email=user@example.com&demo=true
http://localhost:5000/verify-login-otp?email=user@example.com&demo=true
```

When `?demo=true` is present:
- OTP is auto-fetched from debug endpoint
- Form fields are auto-populated
- Form auto-submits after 700ms

#### Check Latest OTP
**Development only** (requires Flask debug mode):
```
http://localhost:5000/_debug/get-latest-otp?email=user@example.com
```

Response:
```json
{
  "found": true,
  "otp": "123456"
}
```

### Testing Workflow

1. **Start Application**
   ```bash
   python app.py
   ```

2. **Register New Account**
   - Visit http://localhost:5000/register
   - Fill form with test data
   - Check console for OTP: `📱 OTP Code: 123456`

3. **Manual Verification**
   - Visit http://localhost:5000/verify-otp?email=user@example.com
   - Enter OTP manually
   - Submit

4. **Auto-filled Verification**
   - Visit http://localhost:5000/verify-otp?email=user@example.com&demo=true
   - OTP auto-populates and submits
   - Redirects to dashboard

5. **Login Test**
   - Visit http://localhost:5000/login
   - Enter email/phone and password
   - Follow same OTP verification process

## API Endpoints

### Authentication

#### Register
```
POST /api/auth/register
Content-Type: application/json

{
  "full_name": "John Doe",
  "email": "john@example.com",
  "password": "SecurePass123",
  "confirm_password": "SecurePass123",
  "age": 18,
  "learning_level": "intermediate",
  "phone_number": "+1234567890",
  "interests": ["Python", "AI"]
}

Response (201 Created):
{
  "success": true,
  "message": "Registration successful",
  "email": "john@example.com",
  "phone_masked": "***-***-7890",
  "otp_sent_to": ["email", "sms"],
  "redirect": "/verify-otp?email=john@example.com"
}
```

#### Login
```
POST /api/auth/login
Content-Type: application/json

{
  "email_or_phone": "john@example.com",
  "password": "SecurePass123"
}

Response (200 OK):
{
  "success": true,
  "message": "OTP sent",
  "otp_sent_to": ["email", "sms"],
  "redirect": "/verify-login-otp?email=john@example.com"
}
```

#### Verify Registration OTP
```
POST /api/auth/verify-otp
Content-Type: application/json

{
  "email": "john@example.com",
  "otp_code": "123456"
}

Response (200 OK):
{
  "success": true,
  "message": "OTP verified",
  "redirect": "/"
}
```

#### Verify Login OTP
```
POST /api/auth/verify-login-otp
Content-Type: application/json

{
  "email": "john@example.com",
  "otp_code": "1234"
}

Response (200 OK):
{
  "success": true,
  "message": "Login successful",
  "redirect": "/"
}
```

### Student Profile

#### Get Profile
```
GET /api/student/profile

Response (200 OK):
{
  "success": true,
  "user_id": 1,
  "email": "john@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "age": 18,
  "phone_number": "+1234567890",
  "learning_level": "intermediate",
  "interests": ["Python", "AI"],
  "bio": "Passionate learner",
  "avatar_url": "https://...",
  "courses_completed": 5,
  "learning_hours": 120,
  "certifications": 2,
  "created_at": "2024-01-15T10:30:00",
  "updated_at": "2024-01-20T15:45:00"
}
```

#### Update Profile
```
POST /api/student/profile/update
Content-Type: application/json

{
  "first_name": "Jane",
  "age": 19,
  "interests": ["Python", "AI", "Web Development"],
  "bio": "Updated bio"
}

Response (200 OK):
{
  "success": true,
  "message": "Profile updated successfully",
  "field": "interests"
}
```

#### Change Password
```
POST /api/student/change-password
Content-Type: application/json

{
  "current_password": "OldPass123",
  "new_password": "NewPass456",
  "confirm_password": "NewPass456"
}

Response (200 OK):
{
  "success": true,
  "message": "Password changed successfully"
}
```

## Error Handling

All errors include structured JSON response:
```json
{
  "success": false,
  "message": "User-friendly message",
  "expected": "What was expected",
  "field": "field_name",
  "hint": "Suggestion to fix",
  "min_required": 8,
  "action": "Try again with"
}
```

Examples:
- **Weak Password**: "Password must be at least 8 characters with upper, lower, and number"
- **Invalid Email**: "Email format is incorrect (e.g., user@example.com)"
- **OTP Expired**: "OTP expired. Request a new code"
- **Max Attempts**: "Too many attempts. Try again in 10 minutes"

## Production Deployment

### Security Checklist

1. **Set FLASK_ENV to production** (disables debug mode and debug endpoints)
   ```env
   FLASK_ENV=production
   ```

2. **Generate strong SECRET_KEY** in app.py:
   ```python
   app.config['SECRET_KEY'] = os.urandom(32).hex()  # Generate random key
   ```

3. **Enable Twilio** for real SMS:
   ```env
   TWILIO_ENABLED=True
   TWILIO_ACCOUNT_SID=AC...
   TWILIO_AUTH_TOKEN=...
   TWILIO_PHONE_NUMBER=+1...
   ```

4. **Set up email credentials** in email_service.py for production SMTP

5. **Use environment variables** for all sensitive data (never commit to git)

6. **Enable HTTPS** in production (update SESSION_COOKIE_SECURE = True)

7. **Database**: Switch from SQLite to PostgreSQL/MongoDB for production

### Disabling Debug Features in Production

When `FLASK_ENV=production`:
- `/_debug/get-latest-otp` endpoint is automatically disabled
- Debug mode is turned off in Flask
- Stack traces are hidden from users
- Console errors are logged instead of displayed

## File Structure

```
.
├── app.py                          # Flask main application
├── database.py                     # SQLite database setup
├── email_service.py                # OTP generation and delivery
├── .env.example                    # Environment variables template
├── .env                            # Local environment (git ignored)
├── templates/
│   ├── register.html               # Registration form
│   ├── login.html                  # Login form
│   ├── verify_otp.html             # Registration OTP verification
│   ├── verify_login_otp.html       # Login OTP verification
│   ├── dashboard.html              # Student dashboard
│   └── profile.html                # Student profile page
└── static/
    ├── auth.js                     # Authentication logic
    ├── student.js                  # Student profile logic
    └── style.css                   # Global styling
```

## Troubleshooting

### SMS Not Sending

**Demo Mode (TWILIO_ENABLED=False):**
- Check console output for OTP code
- Look for "SMS prepared for" message

**Production Mode (TWILIO_ENABLED=True):**
1. Verify Twilio credentials in .env:
   ```bash
   echo $TWILIO_ACCOUNT_SID
   echo $TWILIO_AUTH_TOKEN
   ```

2. Check if Twilio library installed:
   ```bash
   pip install twilio
   ```

3. Verify phone number format:
   - Must include country code: +1234567890
   - Not: 1234567890

4. Check Twilio account:
   - Verify phone is in verified recipients (free trial only)
   - Check account balance

### OTP Not Received

**Email Mode:**
1. Check spam/junk folder
2. Verify SMTP credentials in .env
3. Check application logs for errors

**SMS Mode:**
1. Verify phone number during registration (format: +country_code + number)
2. Check Twilio account active
3. Monitor console/logs for delivery errors

### Debug Endpoint Not Working

The `/_debug/get-latest-otp` endpoint only works in development mode:
```
FLASK_ENV=development  # Required for debug endpoint
```

In production (`FLASK_ENV=production`), endpoint returns 404.

## Support & Documentation

- [Twilio SMS Documentation](https://www.twilio.com/docs/sms)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [python-dotenv](https://github.com/theskumar/python-dotenv)

## License

Educational project for TeachAI platform.
