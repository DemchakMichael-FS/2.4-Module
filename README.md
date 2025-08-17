# Auth0 Flask Demo - Module 2.4 Assignment

A Flask web application demonstrating Auth0 integration with Gmail login, protected routes, session handling, and Jinja template conditionals.

## Features

- ✅ Auth0 integration with Gmail login
- ✅ Protected `/settings` route with `@login_required` decorator
- ✅ Session handling with `session["nickname"]` and user picture
- ✅ Jinja conditionals in templates (`{% if nickname %}`)
- ✅ Content loading from JSON response (profile picture in `<img>` tag)
- ✅ Modern Bootstrap UI with responsive design

## Project Structure

```
auth0-flask/
├── app.py                 # Main Flask application
├── .env.example          # Environment variables template
├── requirements.txt      # Python dependencies
├── README.md            # This file
└── templates/
    ├── base.html        # Base template with navigation
    ├── index.html       # Home page with login/logout links
    └── settings.html    # Protected settings page
```

## Setup Instructions

### 1. Install Dependencies

```bash
# Create a virtual environment (recommended)
python -m venv venv
venv\Scripts\activate  # On Windows
# source venv/bin/activate  # On macOS/Linux

# Install required packages
pip install -r requirements.txt
```

### 2. Configure Auth0

1. **Create Auth0 Account**: Go to [auth0.com](https://auth0.com) and create a free account
2. **Create Application**: 
   - Go to Applications → Create Application
   - Choose "Regular Web Applications"
   - Select Python/Flask
3. **Configure Application Settings**:
   - **Allowed Callback URLs**: `http://localhost:5000/callback`
   - **Allowed Logout URLs**: `http://localhost:5000/`
   - **Allowed Web Origins**: `http://localhost:5000`
4. **Enable Gmail Login**:
   - Go to Authentication → Social
   - Enable Google and configure with your Google OAuth credentials
   - Or use Auth0's dev keys for testing

### 3. Environment Configuration

1. Copy the example environment file:
   ```bash
   copy .env.example .env  # On Windows
   # cp .env.example .env  # On macOS/Linux
   ```

2. Edit `.env` with your Auth0 credentials:
   ```
   AUTH0_DOMAIN=your-tenant.us.auth0.com
   AUTH0_CLIENT_ID=your_client_id_here
   AUTH0_CLIENT_SECRET=your_client_secret_here
   SECRET_KEY=your-secure-random-secret-key
   ```

### 4. Run the Application

```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Demo Flow (< 3 minutes)

1. **Visit Home Page**: Navigate to `http://localhost:5000`
2. **Login**: Click "Login with Gmail" → redirects to Auth0 → login with Gmail
3. **View Protected Route**: After login, click "Go to Settings" or navigate to `/settings`
4. **Verify Data**: Settings page shows:
   - Nickname from JSON response
   - Profile picture loaded in `<img>` tag
   - Full user data from Auth0
5. **Test Protection**: Logout and try accessing `/settings` directly → redirects to login

## Rubric Requirements Met

| Requirement | Implementation | Location |
|-------------|---------------|----------|
| Protected route with sessions logic | `@login_required` decorator on `/settings` | `app.py:25-31, 73-79` |
| New view template with Jinja condition | `{% if nickname %}` block | `templates/settings.html:9` |
| Session handling with new variable | `session["nickname"]` storage | `app.py:48-52` |
| Content loading | `<img src="{{ picture }}">` | `templates/settings.html:17` |

## Key Code Highlights

### Protected Route Implementation
```python
@app.route('/settings')
@login_required
def settings():
    return render_template('settings.html',
                         nickname=session.get('nickname'),
                         picture=session.get('picture'))
```

### Session Data Parsing
```python
# Parse user info from Auth0 JSON response
user_info = token.get('userinfo')
session['nickname'] = user_info.get('nickname', user_info.get('name', 'User'))
session['picture'] = user_info.get('picture', '')
```

### Jinja Conditional Template
```html
{% if nickname %}
    <h5>Welcome, {{ nickname }}!</h5>
    <img src="{{ picture }}" alt="Profile Picture">
{% else %}
    <p>Please log in to view your settings.</p>
{% endif %}
```

## Troubleshooting

- **Import Error**: Ensure all dependencies are installed with `pip install -r requirements.txt`
- **Auth0 Error**: Verify your `.env` file has correct Auth0 credentials
- **Callback Error**: Check that callback URL in Auth0 matches `http://localhost:5000/callback`
- **Session Issues**: Ensure `SECRET_KEY` is set in your `.env` file

## Technologies Used

- **Flask 2.3.3**: Web framework
- **Authlib 1.2.1**: OAuth/Auth0 integration
- **python-dotenv 1.0.0**: Environment variable management
- **Bootstrap 5.1.3**: Frontend styling
- **Jinja2**: Template engine (included with Flask)
