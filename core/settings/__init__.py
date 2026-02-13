import os

from .base import *  # noqa: F403

ENVIRONMENT = os.getenv("DJANGO_ENV", "dev").lower()

if ENVIRONMENT in ("prod", "production"):
    from .prod import *  # noqa: F403
else:
    from .dev import *  # noqa: F403
