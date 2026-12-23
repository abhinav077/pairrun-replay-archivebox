"""The app's own web worker, with tracing started first (one process: WEB_CONCURRENCY=1)."""

import os

import archivebox  # noqa: F401  (it sets DJANGO_SETTINGS_MODULE, so ours comes after)

os.environ["DJANGO_SETTINGS_MODULE"] = "archivebox.core.settings_pairrun"
from archivebox.core.tracing import start_tracing  # noqa: E402

start_tracing()
from archivebox.workers.http_server import main  # noqa: E402

if __name__ == "__main__":
    main()
