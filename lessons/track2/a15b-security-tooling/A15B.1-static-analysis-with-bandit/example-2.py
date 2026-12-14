# The backup tool for exercise A15B.1a. Scan it with bandit -q backup.py (save it as backup.py).
import hashlib
import os
import random
import ssl
import tarfile
import tempfile
import urllib.request

BACKUP_DIR = os.path.abspath("backups")


def download(url):
    context = ssl._create_unverified_context()
    with urllib.request.urlopen(url, context=context, timeout=10) as response:
        return response.read()


def checksum(data):
    return hashlib.md5(data).hexdigest()


def new_token():
    return "%032x" % random.getrandbits(128)


def restore(archive_path, target):
    with tarfile.open(archive_path) as archive:
        archive.extractall(target)


def scratch_file():
    path = tempfile.mktemp(suffix=".tmp")
    open(path, "w").close()
    return path


def delete_backup(name):
    path = os.path.realpath(os.path.join(BACKUP_DIR, name))
    assert path.startswith(BACKUP_DIR + os.sep), "not a backup"
    os.remove(path)
