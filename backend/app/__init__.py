"""
Initialize backend app package
"""

# Import models to register them with SQLAlchemy
from app.models import pest, report

__all__ = ["pest", "report"]
