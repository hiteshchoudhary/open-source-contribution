"""Check staged files or every commit in an incoming Git revision range."""

import re
import subprocess
import sys
from pathlib import PurePosixPath

MAX_BYTES = 5 * 1024 * 1024
GENERATED_DIRS = {"node_modules", "__pycache__", ".venv", ".next", ".nuxt",
                  ".pytest_cache", ".mypy_cache", ".ruff_cache", ".dart_tool",
                  ".upstream-skills", ".skill-export", ".terraform", "coverage"}
BLOCKED_SUFFIXES = {
    ".log", ".tmp", ".pyc", ".pyo", ".class", ".o", ".obj", ".exe", ".msi", ".dll", ".so", ".dylib",
    ".zip", ".gz", ".bz2", ".xz", ".7z", ".rar", ".tar", ".whl", ".jar", ".apk",
    ".mp4", ".mov", ".mkv", ".webm", ".avi", ".mp3", ".wav", ".m4a", ".flac", ".ogg",
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".avif", ".psd",
    ".pdf", ".docx", ".xlsx", ".pptx", ".sqlite", ".sqlite3", ".db", ".dump",
    ".pem", ".key", ".p12", ".pfx", ".jks", ".kdbx",
}
SECRET_NAMES = {"credentials.json", "service-account.json", "secrets.json",
                "secrets.yml", "secrets.yaml", "id_rsa", "id_ed25519", ".netrc", ".npmrc.local"}
ENV_TEMPLATES = {".env.example", ".env.sample", ".env.template"}
DIFF_OPTIONS = ("--raw", "--no-abbrev", "--no-renames", "--diff-filter=AMT", "-z")


def git(*args, input_data=None):
    return subprocess.check_output(("git", *args), input=input_data)


def changed_files():
    if len(sys.argv) == 1:
        diffs = [("staged", git("diff", "--cached", *DIFF_OPTIONS))]
    elif len(sys.argv) == 2:
        commits = git("rev-list", "--parents", sys.argv[1]).decode().splitlines()
        diffs = (
            (sha, git("diff-tree", "--root", "--no-commit-id", "-r", *DIFF_OPTIONS,
                      *parents[:1], sha))
            for sha, *parents in (line.split() for line in commits)
        )
    else:
        raise SystemExit("Usage: python check-commit-files.py [<base>..<head>]")

    for commit, raw in diffs:
        records = iter(raw.split(b"\0")[:-1])
        for metadata, path in zip(records, records):
            _, mode, _, oid, _ = metadata.split()
            yield commit, PurePosixPath(path.decode("utf-8", "surrogateescape")), mode, oid


def blocked_path(path):
    name = path.name.lower()
    if name in SECRET_NAMES or (
        (name == ".env" or name.startswith(".env.")) and name not in ENV_TEMPLATES
    ):
        return "credential filename"
    if (path.suffix.lower() in BLOCKED_SUFFIXES or name in {".ds_store", "thumbs.db"}
        or any(part.lower() in GENERATED_DIRS or part.lower().startswith("bazel-")
               for part in path.parts[:-1])
        or (len(path.parts) > 1 and path.parts[0].lower() in {"dist", "out", "renders"})):
        return "generated file, binary, media, archive or private document"
    return None


def blocked_blob(oid, sizes):
    if sizes[oid] > MAX_BYTES:
        return "exceeds 5 MiB"
    data = git("cat-file", "blob", oid.decode())
    if b"\x00" in data:
        return "binary content"
    if re.search(rb"-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY(?: BLOCK)?-----", data):
        return "private key content"
    return None


def main():
    files = list(changed_files())
    blobs = dict.fromkeys(oid for _, _, mode, oid in files if mode != b"160000")
    sizes = {}
    if blobs:
        metadata = git("cat-file", "--batch-check=%(objectname) %(objectsize)",
                       input_data=b"\n".join(blobs) + b"\n")
        sizes = {oid: int(size) for oid, size in map(bytes.split, metadata.splitlines())}

    blob_reasons = {}
    failed = False
    for commit, path, mode, oid in files:
        reason = blocked_path(path)
        if not reason and mode != b"160000":
            if oid not in blob_reasons:
                blob_reasons[oid] = blocked_blob(oid, sizes)
            reason = blob_reasons[oid]
        if reason:
            print(f"{commit[:12]} {str(path)!r}: {reason}", file=sys.stderr)
            failed = True
    return failed


if __name__ == "__main__":
    sys.exit(main())
