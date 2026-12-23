# Snapshots to show in pairrun's runs: 60 public pages in one finished crawl. The same every time.
import uuid
from datetime import datetime, timedelta, timezone

from archivebox.core.models import Snapshot, Tag
from archivebox.crawls.models import Crawl

start = datetime(2026, 1, 1, tzinfo=timezone.utc)
urls = [f"https://site{i:02}.example.com/page" for i in range(1, 61)]
crawl = Crawl.objects.create(urls="\n".join(urls), status="sealed", retry_at=None, config={"PERMISSIONS": "public"}, created_at=start)
tags = [Tag.objects.create(name=f"tag{i:02}") for i in range(1, 11)]
for i, url in enumerate(urls, 1):
    at = start + timedelta(minutes=i)
    snapshot = Snapshot.objects.create(
        id=uuid.UUID(f"01940000-0000-7000-8000-{i:012x}"), url=url, crawl=crawl, title=f"Pairrun page {i:02}", timestamp=str(at.timestamp()), bookmarked_at=at, created_at=at,
        downloaded_at=at, status="sealed", retry_at=None, config={"PERMISSIONS": "public"},
    )
    snapshot.add_tag_ids([tags[(i + n) % 10].pk for n in (0, 3)])
# save() sets a new page to private; what makes it public in the app is this same setting.
Snapshot.objects.filter(crawl=crawl).update(config={"PERMISSIONS": "public"})
