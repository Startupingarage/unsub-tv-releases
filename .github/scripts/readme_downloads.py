"""Resolve the latest complete TV bundle and Windows Setup independently."""
import json
import os
from pathlib import Path
import re
import subprocess
import time

REPO = "Startupingarage/unsub-tv-releases"
BASE = f"https://github.com/{REPO}/releases"
FILES = {
    "android": r"UnsubTV-Companion-\d[\w.-]*\.apk",
    "tv": r"UnsubTV-\d[\w.-]*-\d+\.apk",
    "checksums": r"SHA256SUMS\.txt",
}

VERSION = r"[0-9]+\.[0-9]+\.[0-9]+"
TV_TAG = re.compile(rf"v?{VERSION}(?:-[a-zA-Z0-9.-]+)?")
SETUP_TAG = re.compile(rf"setup-v({VERSION})")
SETUP_FILE = re.compile(rf"UnsubTV-Setup-({VERSION})\.(exe|zip)")


def latest_bundle(releases, wait_for=""):
    """Read published, fully uploaded assets only. Ignore unrelated components."""
    bundles, installers = [], []
    pending = TV_TAG.fullmatch(wait_for) or SETUP_TAG.fullmatch(wait_for)
    for release in releases:
        if release["draft"] or not release["published_at"]:
            continue
        tag = release["tag_name"]
        standalone = SETUP_TAG.fullmatch(tag)
        if not standalone and not TV_TAG.fullmatch(tag):
            continue
        if tag == wait_for:
            pending = None
            if any(SETUP_FILE.fullmatch(a["name"]) and (a["state"] != "uploaded" or not a["size"])
                   for a in release["assets"]):
                return None
        assets = [a["name"] for a in release["assets"] if a["state"] == "uploaded" and a["size"]]
        files = [m for name in assets if (m := SETUP_FILE.fullmatch(name))]
        if standalone:
            files = [m for m in files if m[1] == standalone[1]]
        # A publish event can arrive before the last asset finishes uploading.
        if not files or "SHA256SUMS.txt" not in assets or (standalone and "VERSION.json" not in assets):
            if tag == wait_for:
                return None
            continue
        published = (release["published_at"], release["id"])
        prefix = f"{BASE}/download/{tag}/"
        if not standalone:
            links = {"release": f"{BASE}/tag/{tag}"}
            for key, pattern in FILES.items():
                matches = [n for n in assets if re.fullmatch(pattern, n, re.ASCII)]
                if len(matches) > 1:
                    raise ValueError(f"Ambiguous {key} download for {tag}")
                if not matches:
                    break
                links[key] = prefix + matches[0]
            if not FILES.keys() <= links.keys():
                if tag == wait_for:
                    return None
                continue
            # Older releases predate Bridge.
            for key, name in (("bridge_apk", "Unsub-TV-Bridge.apk"), ("bridge_exe", "Unsub-TV-Bridge.exe")):
                if name in assets:
                    links[key] = prefix + name
            bundles.append((published, tag.removeprefix("v"), release["prerelease"], links))
        # Prefer EXE only at the same numeric version. A newer ZIP still wins.
        for match in files:
            version = tuple(map(int, match[1].split(".")))
            installers.append((version, match[2] == "exe", published, prefix, match[0], tag))
    if pending or not bundles or not installers:
        return None
    _, version, testing, links = max(bundles, key=lambda x: x[0])
    _, _, _, prefix, filename, tag = max(installers)
    links["windows"] = prefix + filename
    links["windows_checksums"] = prefix + "SHA256SUMS.txt"
    links["windows_release"] = f"{BASE}/tag/{tag}"
    return version, testing, links


def render(text, lang, bundle):
    version, testing, links = bundle

    def replace_one(pattern, value):
        nonlocal text
        text, count = re.subn(pattern, lambda m: m[1] + value + m[2], text, flags=re.M)
        if count != 1:
            raise ValueError(f"{lang}: expected one match for {pattern}, found {count}")

    for key, url in links.items():
        replace_one(rf"^(\[{key}\]: )\S+()$", url)
        if key in ("android", "windows", "tv"):
            replace_one(rf'^(<a href=")[^"]+("><img [^>]+src="\.github/readme/btn-{key}-{lang}\.svg")', url)
    setup = SETUP_FILE.fullmatch(links["windows"].rsplit("/", 1)[1])
    replace_one(r"(\[Setup )(?:EXE|ZIP)(?: [0-9.]+)?(\]\[windows\])",
                f"{setup[2].upper()} {setup[1]}")
    channel = ("альфа" if lang == "ru" else "alpha") if testing else (
        "стабильная" if lang == "ru" else "stable"
    )
    replace_one(r'^(<sub><a href=")[^"]+"><b>[^<]+(</b></a>)',
                f'{links["release"]}"><b>{version} · {channel}')
    for key, label in (("checksums", "SHA256SUMS"), ("windows_checksums", "SHA256SUMS Setup")):
        replace_one(rf'(<a href=")[^"]+/SHA256SUMS[.]txt(">{label}</a>)', links[key])
    return text


def main():
    for attempt in range(20):
        pages = json.loads(subprocess.check_output([
            "gh", "api", f"repos/{REPO}/releases?per_page=100", "--paginate", "--slurp",
        ]))
        bundle = latest_bundle([r for page in pages for r in page], os.getenv("PUBLISHED_TAG", ""))
        if bundle:
            break
        if attempt < 19:
            time.sleep(20)
    else:
        raise RuntimeError("Incomplete release. Re-run after uploading all installers and SHA256SUMS.txt.")

    updates = {}
    for name, lang in (("README.md", "ru"), ("README.en.md", "en")):
        path = Path(name)
        updates[path] = render(path.read_text(encoding="utf-8"), lang, bundle)
    for path, text in updates.items():
        path.write_bytes(text.encode("utf-8"))
    print(f"Checked both READMEs against TV {bundle[0]} and {bundle[2]['windows'].rsplit('/', 1)[1]}")


if __name__ == "__main__":
    main()
