from functools import wraps
from flask import request, g, jsonify
from firebase_admin import auth as fb_auth
import firebase_client  # noqa: F401  (ensures app is initialised)


def require_auth(roles=None):
    """Verify the Firebase ID token in `Authorization: Bearer <token>`.
    Optional `roles` restricts access using the `role` custom claim
    (patient | doctor | admin). Default role is patient."""
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            header = request.headers.get("Authorization", "")
            if not header.startswith("Bearer "):
                return jsonify(error="Missing bearer token"), 401
            try:
                firebase_client.get_db()
                claims = fb_auth.verify_id_token(header[7:])
            except Exception:
                return jsonify(error="Invalid or expired token"), 401
            g.uid = claims["uid"]
            g.role = claims.get("role", "patient")
            if roles and g.role not in roles:
                return jsonify(error="Forbidden"), 403
            return fn(*args, **kwargs)
        return wrapper
    return decorator
