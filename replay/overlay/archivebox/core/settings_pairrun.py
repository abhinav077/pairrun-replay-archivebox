"""The app's own settings, plus the line of the view for pairrun."""

from archivebox.core.settings import *  # noqa: F403
from archivebox.core.settings import MIDDLEWARE as APP_MIDDLEWARE

MIDDLEWARE = [*APP_MIDDLEWARE, "archivebox.core.tracing.ViewLineMiddleware"]
