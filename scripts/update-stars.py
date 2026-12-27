#!/usr/bin/env python3
"""README.md içindeki GitHub repo yıldız sayılarını GitHub API ile günceller.

Sadece Python 3 standart kütüphanesini kullanır (ek paket kurulumu gerektirmez).

Kullanım:
    # Değişiklikleri kaydetmeden önizleme:
    python3 scripts/update-stars.py --dry-run

    # README.md dosyasını yerinde güncelleme (rate limit için GITHUB_TOKEN önerilir):
    GITHUB_TOKEN=ghp_xxx python3 scripts/update-stars.py
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

# Tablo satırındaki ilk GitHub repo linkini ve hemen ardından gelen yıldız sütununu yakalar.
# Örnek: | [obra/superpowers](https://github.com/obra/superpowers) | ~340k | ...
TABLE_ROW_PATTERN = re.compile(
    r"^(?P<prefix>\|\s*\[[^\]]+\]\(https://github\.com/"
    r"(?P<owner>[A-Za-z0-9_.-]+)/(?P<repo>[A-Za-z0-9_.-]+)\)"
    r"[^|]*\|\s*)"
    r"(?P<stars>[^|]+?)"
    r"(?P<suffix>\s*\|.*)$"
)


def format_stars(count: int) -> str:
    """Ham yıldız sayısını okunabilir yaklaşık biçime dönüştürür (örn. ~213k, ~10.1k)."""
    if count >= 100_000:
        return f"~{round(count / 1000)}k"
    if count >= 10_000:
        return f"~{count / 1000:.1f}k".replace(".0k", "k")
    if count >= 1_000:
        return f"~{count / 1000:.1f}k"
    return f"~{count}"


def fetch_star_count(owner: str, repo: str, token: str | None) -> int | None:
    """GitHub REST API üzerinden tek bir deponun stargazers_count değerini çeker."""
    url = f"https://api.github.com/repos/{owner}/{repo}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "ai-agent-skills-hub-star-updater",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            payload = json.loads(response.read().decode("utf-8"))
            stars = payload.get("stargazers_count")
            return int(stars) if isinstance(stars, int) else None
    except urllib.error.HTTPError as exc:
        if exc.code == 403:
            print(
                f"[UYARI] GitHub API rate limit aşıldı ({owner}/{repo}). "
                "GITHUB_TOKEN ortam değişkenini ayarlayıp tekrar deneyin.",
                file=sys.stderr,
            )
        else:
            print(
                f"[UYARI] {owner}/{repo} alınamadı (HTTP {exc.code}).",
                file=sys.stderr,
            )
        return None
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        print(f"[UYARI] {owner}/{repo} ağ/veri hatası: {exc}", file=sys.stderr)
        return None


def update_readme(readme_path: Path, dry_run: bool, delay: float) -> int:
    """README.md tablosundaki yıldız sütunlarını günceller."""
    if not readme_path.is_file():
        print(f"[HATA] Dosya bulunamadı: {readme_path}", file=sys.stderr)
        return 1

    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        print(
            "[BİLGİ] GITHUB_TOKEN tanımlı değil; anonim rate limit (60 istek/saat) kullanılıyor."
        )

    original_lines = readme_path.read_text(encoding="utf-8").splitlines(keepends=True)
    updated_lines: list[str] = []
    updated_count = 0
    checked_count = 0

    for line in original_lines:
        stripped = line.rstrip("\r\n")
        newline = line[len(stripped) :]
        match = TABLE_ROW_PATTERN.match(stripped)

        if not match:
            updated_lines.append(line)
            continue

        owner = match.group("owner")
        repo = match.group("repo")
        old_stars = match.group("stars").strip()
        checked_count += 1

        live_stars = fetch_star_count(owner, repo, token)
        if live_stars is None:
            updated_lines.append(line)
        else:
            new_stars = format_stars(live_stars)
            if new_stars != old_stars:
                print(f"[GÜNCELLEME] {owner}/{repo}: {old_stars} -> {new_stars} (tam: {live_stars:,})")
                new_line = f"{match.group('prefix')}{new_stars}{match.group('suffix')}{newline}"
                updated_lines.append(new_line)
                updated_count += 1
            else:
                print(f"[AYNI] {owner}/{repo}: {old_stars} (tam: {live_stars:,})")
                updated_lines.append(line)

        if delay > 0:
            time.sleep(delay)

    print(f"\nÖzet: {checked_count} repo kontrol edildi, {updated_count} satır değişti.")

    if dry_run:
        print("[DRY-RUN] Dosyaya yazılmadı.")
        return 0

    if updated_count > 0:
        readme_path.write_text("".join(updated_lines), encoding="utf-8")
        print(f"[TAMAM] Güncellendi: {readme_path}")
    else:
        print("[TAMAM] Değişiklik gerekmedi.")
    return 0


def parse_args() -> argparse.Namespace:
    default_readme = Path(__file__).resolve().parent.parent / "README.md"
    parser = argparse.ArgumentParser(
        description="README.md içindeki GitHub repo yıldız sayılarını günceller."
    )
    parser.add_argument(
        "--readme",
        type=Path,
        default=default_readme,
        help=f"Güncellenecek README.md yolu (varsayılan: {default_readme})",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Değişiklikleri dosyaya yazmadan sadece ekrana yazdırır.",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=0.25,
        help="API istekleri arasındaki bekleme süresi, saniye (varsayılan: 0.25).",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    return update_readme(args.readme, args.dry_run, args.delay)


if __name__ == "__main__":
    raise SystemExit(main())
