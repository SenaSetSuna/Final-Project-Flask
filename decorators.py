from functools import wraps
from flask import session, redirect, url_for, flash

def role_required(allowed_role):
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'user' not in session:
                flash("Silakan login terlebih dahulu.", "warning")
                return redirect(url_for('login'))
                        
            if session.get('akses') != allowed_role:
                flash(f"Akses ditolak! Halaman ini khusus untuk {allowed_role}.", "danger")
                return redirect(url_for('home'))
                
            return f(*args, **kwargs)
        return decorated_function
    return decorator