from pathlib import Path
from django.core.management.base import BaseCommand
from django.core.files import File
from mediahub.models import MediaItem

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".heic"}

class Command(BaseCommand):
    help = "Import photos from a folder into MediaItem (photo)."

    def add_arguments(self, parser):
        parser.add_argument("src", type=str, help="Source folder, e.g. /Users/vlad/Downloads")
        parser.add_argument("--limit", type=int, default=500, help="Max files to import")
        parser.add_argument("--dry-run", action="store_true", help="Do not write to DB")

    def handle(self, *args, **opts):
        src = Path(opts["src"]).expanduser().resolve()
        if not src.exists() or not src.is_dir():
            self.stderr.write(self.style.ERROR(f"Folder not found: {src}"))
            return

        files = []
        for p in src.iterdir():
            if p.is_file() and p.suffix.lower() in IMAGE_EXTS:
                files.append(p)

        files = sorted(files)[: opts["limit"]]
        self.stdout.write(f"Found {len(files)} image(s) in {src}")

        created = 0
        skipped = 0

        for p in files:
            # анти-дубль: якщо вже є запис з таким title, пропускаємо
            title = p.stem
            if MediaItem.objects.filter(kind="photo", title=title).exists():
                skipped += 1
                continue

            if opts["dry_run"]:
                created += 1
                continue

            item = MediaItem(kind="photo", title=title)
            with p.open("rb") as f:
                item.image.save(p.name, File(f), save=False)
            item.save()
            created += 1

        self.stdout.write(self.style.SUCCESS(f"Imported: {created}, skipped: {skipped}"))

