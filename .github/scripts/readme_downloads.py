"""Point both READMEs at one complete published release, including pre-releases."""
import json
from pathlib import Path
import re
import subprocess
import time

REPO = "Startupingarage/unsub-tv-releases"
BASE = f"https://github.com/{REPO}/releases"
FILES = {
    "android": r"UnsubTV-Companion-\d[\w.-]*\.apk",
    "windows": r"UnsubTV-Setup-\d[\w.-]*\.zip",
    "tv": r"UnsubTV-\d[\w.-]*-\d+\.apk",
    "checksums": r"SHA256SUMS\.txt",
}


def latest_bundle(releases):
    published = (r for r in releases if r["published_at"] and not r["draft"])
    release = max(published, key=lambda r: (r["published_at"], r["id"]))
    tag = release["tag_name"]
    if not re.fullmatch(r"v?\d[\w.-]*", tag, re.ASCII):
        raise ValueError(f"Unexpected release tag {tag!r}")
    assets = [a["name"] for a in release["assets"] if a["state"] == "uploaded" and a["size"]]
    links = {"release": f"{BASE}/tag/{tag}"}
    for key, pattern in FILES.items():
        matches = [n for n in assets if re.fullmatch(pattern, n, re.ASCII)]
        if len(matches) > 1:
            raise ValueError(f"Ambiguous {key} download for {tag}")
        if not matches:
            return None  # The release event can arrive while files are uploading.
        links[key] = f"{BASE}/download/{tag}/{matches[0]}"
    # Older releases predate Bridge. Update each link when the asset is present.
    for key, name in (("bridge_apk", "Unsub-TV-Bridge.apk"), ("bridge_exe", "Unsub-TV-Bridge.exe")):
        if name in assets:
            links[key] = f"{BASE}/download/{tag}/{name}"
    return tag.removeprefix("v"), release["prerelease"], links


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
    channel = ("альфа" if lang == "ru" else "alpha") if testing else (
        "стабильная" if lang == "ru" else "stable"
    )
    replace_one(r'^(<sub><a href=")[^"]+"><b>[^<]+(</b></a>)',
                f'{links["release"]}"><b>{version} · {channel}')
    if '">SHA256SUMS</a>' in text:
        replace_one(r'(<a href=")[^"]+/SHA256SUMS[.]txt(">SHA256SUMS</a>)', links["checksums"])
    return text


def main():
    for attempt in range(20):
        pages = json.loads(subprocess.check_output([
            "gh", "api", f"repos/{REPO}/releases?per_page=100", "--paginate", "--slurp",
        ]))
        bundle = latest_bundle([r for page in pages for r in page])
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
    print(f"Checked both READMEs against {bundle[0]}")


if __name__ == "__main__":
    main()
