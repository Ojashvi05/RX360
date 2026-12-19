import firebase_admin
from firebase_admin import credentials, firestore

_db = None


def get_db():
    """Lazy singleton Firestore client (uses GOOGLE_APPLICATION_CREDENTIALS)."""
    global _db
    if _db is None:
        if not firebase_admin._apps:
            firebase_admin.initialize_app(credentials.ApplicationDefault())
        _db = firestore.client()
    return _db
