# Goodbuddies

A senior-friendly social media web platform built with Python and Django, designed around accessible navigation, account onboarding, and multi-language support.

## Project Overview

Goodbuddies focuses on lowering friction for older adults and first-time social users. Rather than dense feeds or complex menus, the interface pairs clear typography and high-contrast header controls with familiar sign-in flows, account recovery, and language selection.

## Architecture & Flow

### Authentication & Accessibility Layer
- **Account Entry:** Dedicated sign-in and sign-up routes with email/password inputs, "Remember Me" persistence, and a forgot-password flow.
- **Language Selector:** Header-level language dropdown (`Select Language`) to support multilingual access.
- **Visual Hierarchy:** Single-row top navigation bar (`Goodbuddies`, `Login`, language switcher) paired with an illustrated global connection graphic on the entry screen.

### Application Request Flow
1. **Entry & Locale Selection:** User opens the sign-in screen and chooses a preferred display language in the header.
2. **Authentication:** Credentials are validated via Django auth / `django-allauth` views and session middleware.
3. **Member Workspace:** Authenticated users enter the social feed and community views (verify exact route names in `urls.py`).

## UI Preview

![Goodbuddies Sign-In Screen](SociaX-main/senior-assistance.png)

> Tip: Save your uploaded screenshot at `senior-assistance.png` (or under `screenshots/` and update the path above) so GitHub renders it directly in the README.

## Technologies Used

- **Backend:** Python, Django, `django-allauth`
- **Frontend:** HTML5, CSS3, JavaScript
- **Database:** Configure per `settings.py` (SQLite for local dev; PostgreSQL/MySQL for production)

## Getting Started

### 1. Installation

Clone the repository, create a virtual environment, and install dependencies:

```bash
git clone [https://github.com/vishnukp08/Goodbuddies-Socialmedia.git](https://github.com/vishnukp08/Goodbuddies-Socialmedia.git)
cd Goodbuddies-Socialmedia
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
