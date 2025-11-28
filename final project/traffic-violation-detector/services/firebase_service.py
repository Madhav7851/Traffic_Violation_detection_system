import logging
from datetime import datetime
from typing import Dict, Optional
import json
from pathlib import Path

logger = logging.getLogger(__name__)


class FirebaseService:
    """Minimal Firebase service stub.

    This class is safe to import without firebase-admin installed or credentials
    present. If credentials and firebase_admin are available, you can extend
    this class to actually write to Firebase. For scaffold/demo we keep an
    in-memory store so tests can run without remote access.
    """

    def __init__(self, credentials_path: str = 'firebase-adminsdk.json', database_url: Optional[str] = None):
        self.credentials_path = credentials_path
        self.database_url = database_url
        self._store = {}  # in-memory store for violations

        creds_file = Path(credentials_path)
        if creds_file.exists():
            logger.info("Credentials file found at %s - you may wire up firebase_admin.", credentials_path)
        else:
            logger.info("No Firebase credentials found; running in local/in-memory mode.")

    def save_violation(self, violation_data: Dict) -> str:
        """Save violation into an in-memory store and return a generated id.

        Replace/extend this method to persist to Firebase using firebase_admin.
        """
        if not isinstance(violation_data, dict):
            raise ValueError("violation_data must be a dict")

        # create a simple id based on timestamp
        vid = 'V' + datetime.utcnow().strftime('%Y%m%d%H%M%S%f')
        violation_data_copy = violation_data.copy()
        violation_data_copy.setdefault('created_at', datetime.utcnow().isoformat())
        self._store[vid] = violation_data_copy

        logger.debug("Saved violation to in-memory store: %s", vid)
        return vid

    def get_violation(self, violation_id: str) -> Optional[Dict]:
        return self._store.get(violation_id)

    def list_violations(self):
        return list(self._store.items())
