# Profile Management System - User Guide

## 📋 Overview

The enhanced profile management system allows students to view and update their registration details, including profile photo uploads. All changes are permanently saved to the database.

---

## ✨ Features

### **1. View Profile (Read-Only Mode)**
When you click "My Profile" from the dropdown menu, you'll see:
- ✓ **Profile Photo** - Circular display of your uploaded photo (or placeholder)
- ✓ **Full Name** - First and Last Name displayed prominently
- ✓ **Email Address** - Your registered email (read-only)
- ✓ **Phone Number** - Contact number on file
- ✓ **Age** - Years old
- ✓ **Learning Level** - (Beginner/Intermediate/Advanced/Expert)
- ✓ **Interests** - Your selected learning interests (comma-separated)
- ✓ **Update Profile Button** - Click to edit your details
- ✓ **Logout Option** - In the user menu dropdown

### **2. Update Profile (Edit Mode)**
Clicking the **"Update Profile"** button switches to edit mode where you can:

#### **A. Upload/Change Profile Photo**
- Click the **camera icon** on the photo
- OR click the **"Choose Photo"** button
- Select an image file from your device
- Supported formats: JPG, PNG, GIF, WebP, etc.
- Max file size: **5MB**
- Preview updates instantly
- File name and size displayed

#### **B. Edit Registration Details**
All fields are editable (except email):
- **First Name** - Update your first name
- **Last Name** - Update your last name
- **Email** - Read-only (shows current email)
- **Phone Number** - Update your phone number
  - Format: (555) 123-4567 or +1-555-123-4567
- **Age** - Update your age (13-120 years)
- **Learning Level** - Select from dropdown:
  - Beginner
  - Intermediate
  - Advanced
  - Expert
- **Interests** - Comma-separated list
  - Example: "Web Development, Data Science, AI/ML"

### **3. Save Changes**
Click the **"Save Changes"** button to:
- ✅ Validate all input data
- ✅ Upload profile photo (if selected)
- ✅ Save all changes to database permanently
- ✅ Update UI with new information
- ✅ Update navbar with new name
- ✅ Show success message
- ✅ Auto-switch back to view mode

### **4. Cancel Editing**
Click the **"Cancel"** button to:
- Discard all changes
- Return to view mode
- Keep original profile data

---

## 🎯 Step-by-Step Guide

### **Viewing Your Profile**
```
1. Click on your username dropdown (top-right of dashboard)
2. Select "My Profile"
3. View all your registered details
4. Profile photo displays in circular frame
5. All registration information visible in read-only mode
```

### **Updating Your Profile**
```
1. With profile modal open, click "Update Profile" button
2. Form switches to edit mode with all fields editable
3. Change any details you want:
   - Edit name, phone, age
   - Select new learning level
   - Update interests list
   - Upload new profile photo
4. Click "Save Changes" to submit
5. See success message and auto-return to view mode
6. All changes permanently saved
```

### **Uploading Profile Photo**
```
1. In edit mode, click camera icon OR "Choose Photo" button
2. Select image from your device
3. Image instantly previews
4. File name and size shown
5. Save profile to store photo
6. Photo appears in view mode and navbar
```

### **Canceling Changes**
```
1. While in edit mode, click "Cancel" button
2. All unsaved changes discarded
3. Return to view mode with original data
4. Profile photo upload cancelled
5. No changes saved to database
```

### **Logging Out**
```
1. Click username dropdown (top-right)
2. Select "Logout"
3. Session cleared
4. Redirected to login page
5. All profile changes saved for next login
```

---

## 📊 Data Persistence

All profile information is **permanently stored** in the database:
- Persistent across sessions
- Data survives app restarts
- Available on next login
- Updates apply immediately

---

## 🔒 Data Validation

### **Required Fields**
- **First Name** - Must not be empty (minimum 2 characters)

### **Optional Fields**
- Last Name, Phone Number, Age, Interests

### **Age Validation**
- Minimum: 13 years
- Maximum: 120 years
- Must be valid number

### **Phone Validation**
- Supports formats: (555) 123-4567, +1-555-123-4567
- Optional field

### **Photo Validation**
- File type: Image only (JPG, PNG, GIF, WebP)
- Max size: 5MB
- Error message if validation fails

---

## 🎨 UI Layout

### **Profile Modal**
```
┌─────────────────────────────────────────┐
│  ⭕ My Profile              ✕           │  ← Header
├─────────────────────────────────────────┤
│                                         │
│   📷 [Profile Photo]             ← View Mode
│   John Doe                             │
│   john.doe@example.com                 │
│                                         │
│   First Name        | Last Name        │
│   john              | doe              │
│   Email (Read-only) | john@example     │
│   Phone             | Age              │
│   (555) 123-4567    | 25               │
│   Learning Level    |                  │
│   Intermediate      |                  │
│   Interests         |                  │
│   Web Dev, Data Sci |                  │
│                                         │
├─────────────────────────────────────────┤
│  [Update Profile] [Cancel] [Save] [Close] │
└─────────────────────────────────────────┘
```

---

## ✅ Success Indicators

| Action | Indicator |
|--------|-----------|
| Photo uploaded | Image previews in real-time |
| File selected | "✅ filename.jpg (123.45 KB)" |
| Changes saved | Green banner: "✅ Profile updated successfully!" |
| Validation error | Red banner with error message |
| Edit mode active | "Update Profile" button hidden, "Save Changes" visible |
| View mode active | "Update Profile" button visible, "Save Changes" hidden |

---

## ⚠️ Error Messages

| Error | Solution |
|-------|----------|
| "First name is required" | Enter a first name |
| "Age must be between 13 and 120" | Enter valid age |
| "Please select an image file" | Choose a JPG, PNG, or GIF |
| "Photo size must be less than 5MB" | Use smaller image file |
| "Failed to update profile" | Click Save again or refresh page |
| "Network error" | Check internet connection and retry |

---

## 🔐 Security & Privacy

- ✓ Email address cannot be changed (read-only for security)
- ✓ Profile data encrypted in transit (HTTPS)
- ✓ Photos stored securely as Base64 data
- ✓ Session-based authentication required
- ✓ User can only edit their own profile

---

## 💾 Data Storage

### **Database Fields**
- `users.first_name` - First name
- `users.last_name` - Last name
- `users.email` - Email address (immutable)
- `users.phone_number` - Phone number
- `users.age` - Age
- `users.learning_level` - Learning level
- `student_profiles.avatar_url` - Profile photo (Base64)
- `student_interests.interest` - Learning interests

---

## 🚀 Keyboard Shortcuts

| Key | Action |
|-----|--------|
| **ESC** | Close profile modal |
| **Click outside modal** | Close profile modal |
| **Enter** | In update mode, focus moves to next field |

---

## 📱 Mobile Responsiveness

- Profile modal adapts to screen size
- Photo upload works on mobile devices
- Touch-friendly buttons and inputs
- Responsive grid layout

---

## 🔄 Profile Photo Details

### **Storage Format**
- Stored as Base64 encoded string
- Embedded in database (no separate file server needed)
- Supports all standard image formats

### **Display**
- Circular frame with border
- 120px (view mode) / 140px (edit mode)
- Instant preview during upload

### **Benefits**
- ✓ No server file uploads needed
- ✓ No external storage dependencies
- ✓ Profile photo travels with user data
- ✓ GDPR compliant (no external file hosting)

---

## 📚 Related Features

- **Registration Form** - Initial profile creation
- **OTP Verification** - Two-factor authentication
- **Dashboard** - Main learning interface
- **Settings** - Additional preferences
- **Logout** - Secure session termination

---

## 🆘 Troubleshooting

### **Photo not updating?**
- Check file size (max 5MB)
- Ensure it's a valid image file
- Try a different image format

### **Changes don't save?**
- Check internet connection
- Refresh page and retry
- Check browser console for errors

### **Photo shows placeholder?**
- No photo uploaded yet
- Click Update Profile to upload
- After saving, photo will display

### **Can't edit email?**
- Email is intentionally read-only
- Contact support to change email
- Security reason: prevents unauthorized changes

---

## 📞 Support

For issues with profile management:
1. Check error messages displayed in modal
2. Verify all required fields are filled
3. Refresh page and try again
4. Contact support@teachai.com

---

**Last Updated:** February 10, 2026  
**Version:** 2.0  
**Status:** ✅ Production Ready
