
class BaseRecord:
    """Parent class for all inventory records."""

    def __init__(self, record_id):
        self._record_id = record_id

    @property
    def record_id(self):
        return self._record_id

    def get_details(self):
        """Return basic record information."""
        return {
            "record_id": self._record_id
        }
