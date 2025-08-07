# backup.py
import argparse
import logging
import os
import sys
import tarfile
from datetime import datetime

def parse_args():
    parser = argparse.ArgumentParser(description="Backup a directory.")
    parser.add_argument("source", nargs="?", default=os.path.expanduser("~/projects"))
    parser.add_argument("--dest", "-d", default=os.path.expanduser("~/backups"))
    return parser.parse_args()

def setup_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        handlers=[logging.StreamHandler(sys.stdout)],
    )

def make_backup(source: str, dest: str):
    if not os.path.exists(source):
        raise FileNotFoundError(f"Source directory does not exist: {source}")
    os.makedirs(dest, exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    archive_name = os.path.join(dest, f"backup_{timestamp}.tar.gz")
    logging.info(f"Creating backup of {source} → {archive_name}")
    with tarfile.open(archive_name, "w:gz") as tf:
        import pdb; pdb.set_trace()
        tf.add(source, arcname=os.path.basename(source))
    logging.info("Backup completed successfully.")
    return archive_name

def main():
    setup_logging()
    args = parse_args()
    try:
        make_backup(args.source, args.dest)
    except Exception as e:
        logging.exception("Backup failed")
        sys.exit(1)

if __name__ == "__main__":
    main()

