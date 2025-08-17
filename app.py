import os
from functools import wraps
from flask import Flask, session, redirect, url_for, render_template, request
from authlib.integrations.flask_client import OAuth
from dotenv import load_dotenv
import json

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')

# Auth0 configuration
oauth = OAuth(app)
auth0 = oauth.register(
    'auth0',
    client_id=os.environ.get('AUTH0_CLIENT_ID'),
    client_secret=os.environ.get('AUTH0_CLIENT_SECRET'),
    authorize_url=f'https://{os.environ.get("AUTH0_DOMAIN")}/authorize',
    access_token_url=f'https://{os.environ.get("AUTH0_DOMAIN")}/oauth/token',
    userinfo_endpoint=f'https://{os.environ.get("AUTH0_DOMAIN")}/userinfo',
    jwks_uri=f'https://{os.environ.get("AUTH0_DOMAIN")}/.well-known/jwks.json',
    client_kwargs={
        'scope': 'openid profile email',
    }
)

def login_required(f):
    """Decorator to require login for protected routes"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def index():
    """Home page with login/logout links"""
    return render_template('index.html', 
                         user=session.get('user'),
                         nickname=session.get('nickname'))

@app.route('/login')
def login():
    """Initiate Auth0 login"""
    redirect_uri = url_for('callback', _external=True)
    return auth0.authorize_redirect(redirect_uri)

@app.route('/callback')
def callback():
    """Handle Auth0 callback and parse user data"""
    try:
        # Get the token from Auth0
        token = auth0.authorize_access_token()
        print(f"Token received: {token}")
        
        # Create a simple user object from available token data
        user_info = {
            'sub': token.get('sub', 'unknown'),
            'name': token.get('name', 'User'),
            'nickname': token.get('nickname', token.get('name', 'User')),
            'email': token.get('email', ''),
            'picture': token.get('picture', '')
        }
        
        # Store user data in session
        session['user'] = user_info
        session['nickname'] = user_info['nickname']
        session['picture'] = user_info['picture']
        session['email'] = user_info['email']
        print(f"User logged in: {session['nickname']}")
        
        return redirect(url_for('index'))
    except Exception as e:
        print(f"Error during callback: {e}")
        return redirect(url_for('index'))

@app.route('/logout')
def logout():
    """Logout and clear session"""
    session.clear()
    
    # Redirect to Auth0 logout URL
    logout_url = f'https://{os.environ.get("AUTH0_DOMAIN")}/v2/logout'
    return_to = url_for('index', _external=True)
    logout_url += f'?returnTo={return_to}&client_id={os.environ.get("AUTH0_CLIENT_ID")}'
    
    return redirect(logout_url)

@app.route('/settings')
@login_required
def settings():
    """Protected settings page - requires login"""
    return render_template('settings.html',
                         nickname=session.get('nickname'),
                         picture=session.get('picture'),
                         email=session.get('email'),
                         user=session.get('user'))

if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)
