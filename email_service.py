"""
Email Service for OTP Verification
Sends OTP codes via email
"""

import smtplib
import secrets
import math
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime, timedelta
import sqlite3

# Email Configuration (Update with your email service)
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "your-email@gmail.com"  # Replace with actual email
SENDER_PASSWORD = "your-app-password"  # Replace with app-specific password

# Twilio Configuration for SMS (Set environment variables for production)
TWILIO_ENABLED = os.environ.get('TWILIO_ENABLED', 'False').lower() == 'true'
TWILIO_ACCOUNT_SID = os.environ.get('TWILIO_ACCOUNT_SID')
TWILIO_AUTH_TOKEN = os.environ.get('TWILIO_AUTH_TOKEN')
TWILIO_PHONE_NUMBER = os.environ.get('TWILIO_PHONE_NUMBER')

# OTP policy (can be overridden with env var)
OTP_MAX_ATTEMPTS = int(os.environ.get('OTP_MAX_ATTEMPTS', '5'))

def generate_otp(length=6):
    """Generate a random OTP code of specified length (4 or 6 digits)"""
    if length not in [4, 6]:
        length = 6  # Default to 6
    return ''.join([str(secrets.randbelow(10)) for _ in range(length)])

def send_otp_email(recipient_email, otp_code):
    """Send OTP to user's email"""
    try:
        # Create email message
        message = MIMEMultipart("alternative")
        message["Subject"] = "TeachAI - Email Verification OTP"
        message["From"] = SENDER_EMAIL
        message["To"] = recipient_email

        # HTML Content
        html = f"""
        <html>
            <head>
                <style>
                    body {{ font-family: Arial, sans-serif; background: linear-gradient(135deg, #f5f6fa 0%, #e8ebed 100%); }}
                    .container {{ max-width: 600px; margin: 0 auto; padding: 20px; background: white; border-radius: 12px; box-shadow: 0 8px 24px rgba(0, 0, 0, 0.15); }}
                    .header {{ text-align: center; margin-bottom: 30px; }}
                    .logo {{ font-size: 28px; font-weight: 700; color: #6c5ce7; margin-bottom: 10px; }}
                    .content {{ text-align: center; }}
                    .otp-box {{ background: linear-gradient(135deg, #6c5ce7, #a29bfe); color: white; padding: 30px; border-radius: 12px; margin: 20px 0; }}
                    .otp-code {{ font-size: 48px; font-weight: 700; letter-spacing: 5px; font-family: monospace; }}
                    .otp-label {{ font-size: 14px; margin-top: 10px; opacity: 0.9; }}
                    .info {{ font-size: 14px; color: #636e72; margin: 20px 0; }}
                    .validity {{ background: #f5f6fa; padding: 15px; border-radius: 8px; margin: 15px 0; }}
                    .footer {{ text-align: center; margin-top: 30px; font-size: 12px; color: #636e72; border-top: 1px solid #e8ebed; padding-top: 15px; }}
                    .security-note {{ background: #fff3cd; padding: 15px; border-radius: 8px; margin: 15px 0; border-left: 4px solid #fdcb6e; }}
                    .security-note strong {{ color: #856404; }}
                </style>
            </head>
            <body>
                <div class="container">
                    <div class="header">
                        <div class="logo">🎓 TeachAI</div>
                        <p>Personalized Learning Platform</p>
                    </div>

                    <div class="content">
                        <h2>Welcome to TeachAI! 🚀</h2>
                        <p>Thank you for registering with us. Please verify your email address by entering the OTP below:</p>

                        <div class="otp-box">
                            <div class="otp-code">{otp_code}</div>
                            <div class="otp-label">One-Time Password</div>
                        </div>

                        <div class="info">
                            <p><strong>Important:</strong> This OTP is valid for <strong>10 minutes</strong> only.</p>
                        </div>

                        <div class="validity">
                            <strong>⏱️ Validity:</strong> 10 minutes from this email<br>
                            <strong>Attempts:</strong> Limited to 5 attempts
                        </div>

                        <div class="security-note">
                            <strong>🔒 Security Notice:</strong> Never share this OTP with anyone. TeachAI support will never ask for your OTP.
                        </div>

                        <p style="margin-top: 20px; font-size: 14px; color: #636e72;">
                            If you didn't register on TeachAI, please ignore this email or contact our support team.
                        </p>
                    </div>

                    <div class="footer">
                        <p>© 2026 TeachAI. All rights reserved.</p>
                        <p>This is an automated message. Please do not reply to this email.</p>
                    </div>
                </div>
            </body>
        </html>
        """

        part = MIMEText(html, "html")
        message.attach(part)

        # Note: For production, use environment variables or secure configuration
        # This is a simplified version - in production, use proper email service
        print(f"✅ OTP Email prepared for {recipient_email}")
        print(f"📧 OTP Code: {otp_code}")
        
        # In production, uncomment and configure:
        # server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        # server.starttls()
        # server.login(SENDER_EMAIL, SENDER_PASSWORD)
        # server.sendmail(SENDER_EMAIL, recipient_email, message.as_string())
        # server.quit()
        
        return True

    except Exception as e:
        print(f"❌ Email sending failed: {str(e)}")
        return False

def send_otp_sms(phone_number, otp_code):
    """Send OTP via SMS (Twilio if enabled, otherwise demo mode)"""
    try:
        formatted_phone = format_phone_number(phone_number)
        
        # If Twilio is enabled and credentials are configured
        if TWILIO_ENABLED and TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN and TWILIO_PHONE_NUMBER:
            try:
                from twilio.rest import Client
                
                client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
                message = client.messages.create(
                    body=f"Your TeachAI verification code is: {otp_code}. Valid for 10 minutes.",
                    from_=TWILIO_PHONE_NUMBER,
                    to=phone_number
                )
                print(f"✅ SMS sent successfully to {formatted_phone}")
                print(f"📱 Twilio Message SID: {message.sid}")
                return True
                
            except ImportError:
                print(f"❌ Twilio library not installed. Install with: pip install twilio")
                print(f"⚠️  Falling back to demo mode for {formatted_phone}")
                print(f"📱 OTP Code: {otp_code}")
                return True
                
            except Exception as e:
                print(f"❌ Twilio SMS failed: {str(e)}")
                print(f"⚠️  Falling back to demo mode for {formatted_phone}")
                print(f"📱 OTP Code: {otp_code}")
                return True
        else:
            # Demo mode - print to console
            if not TWILIO_ENABLED:
                print(f"ℹ️  Twilio disabled (TWILIO_ENABLED not set)")
            elif not TWILIO_ACCOUNT_SID or not TWILIO_AUTH_TOKEN or not TWILIO_PHONE_NUMBER:
                print(f"ℹ️  Twilio credentials missing (check TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_PHONE_NUMBER)")
            
            print(f"✅ SMS prepared for {formatted_phone} (demo mode)")
            print(f"📱 OTP Code: {otp_code}")
            return True
            
    except Exception as e:
        print(f"❌ SMS sending failed: {str(e)}")
        return False

def send_otp_dual(email, phone_number, otp_code):
    """Send OTP to both email and SMS"""
    email_sent = send_otp_email(email, otp_code)
    sms_sent = False
    
    if phone_number:
        sms_sent = send_otp_sms(phone_number, otp_code)
    
    return email_sent or sms_sent, email_sent, sms_sent

def format_phone_number(phone):
    """Format phone number for display"""
    if not phone:
        return None
    # Remove non-digits
    digits = ''.join(filter(str.isdigit, str(phone)))
    if len(digits) == 10:
        return f"+1({digits[:3]}){digits[3:6]}-{digits[6:]}"
    elif len(digits) == 12 and digits.startswith('1'):
        return f"+1({digits[1:4]}){digits[4:7]}-{digits[7:]}"
    else:
        return f"+{digits[-10:]}" if len(digits) >= 10 else phone

def validate_phone_number(phone):
    """Validate phone number format"""
    if not phone:
        return False, "Phone number is required"
    
    digits = ''.join(filter(str.isdigit, str(phone)))
    
    if len(digits) < 10:
        return False, "Phone number must be at least 10 digits. Expected format: (555) 123-4567 or +1-555-123-4567"
    
    return True, None

def validate_email_format(email):
    """Validate email format"""
    import re
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if re.match(pattern, email):
        return True, None
    return False, "Invalid email format. Expected: student@example.com"

def save_otp_to_db(email, otp_code):
    """Save OTP to database"""
    from database import get_db_connection
    
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Set expiry to 10 minutes from now
    expires_at = (datetime.now() + timedelta(minutes=10)).isoformat()
    
    try:
        cursor.execute('''
            INSERT INTO otp_verifications (email, otp_code, expires_at)
            VALUES (?, ?, ?)
        ''', (email, otp_code, expires_at))
        
        conn.commit()
        return True
    except Exception as e:
        print(f"Database error: {str(e)}")
        return False
    finally:
        conn.close()

def verify_otp(email, otp_code):
    """Verify OTP from database"""
    from database import get_db_connection
    
    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        cursor.execute('''
            SELECT * FROM otp_verifications 
            WHERE email = ? AND is_verified = 0
            ORDER BY created_at DESC LIMIT 1
        ''', (email,))
        
        record = cursor.fetchone()
        
        if not record:
            return False, "No OTP found for this email"
        
        # Check if OTP is expired
        if datetime.fromisoformat(record['expires_at']) < datetime.now():
            return False, "OTP has expired. Please request a new one."
        
        # Check attempts
        if record['attempts'] >= OTP_MAX_ATTEMPTS:
            return False, "Maximum attempts exceeded. Please request a new OTP."
        
        # Check OTP code
        if record['otp_code'] != otp_code.strip():
            cursor.execute('''
                UPDATE otp_verifications 
                SET attempts = attempts + 1
                WHERE id = ?
            ''', (record['id'],))
            conn.commit()
            return False, "Invalid OTP code. Please try again."
        
        # Mark as verified
        cursor.execute('''
            UPDATE otp_verifications 
            SET is_verified = 1
            WHERE id = ?
        ''', (record['id'],))
        conn.commit()
        
        return True, "OTP verified successfully"
        
    except Exception as e:
        print(f"Verification error: {str(e)}")
        return False, "Error verifying OTP"
    finally:
        conn.close()

def create_demo_otp(email):
    """Create a demo OTP for testing (remove in production)"""
    otp_code = generate_otp()
    save_otp_to_db(email, otp_code)
    return otp_code
