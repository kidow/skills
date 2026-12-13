"""Search public Hub metadata without credentials or weight downloads."""
import argparse
import json
import sys
from urllib.parse import urlencode
from urllib.request import urlopen


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?", default="")
    parser.add_argument("--task", help="Hub pipeline tag")
    parser.add_argument("--sort", choices=["createdAt", "downloads", "lastModified"])
    parser.add_argument("--limit", type=int, default=10, choices=range(1, 31))
    args = parser.parse_args()
    if not (args.query.strip() or args.task):
        parser.error("Provide a model name or --task")
    params = {"limit": args.limit}
    if args.query:
        params["search"] = args.query
    if args.task:
        params["pipeline_tag"] = args.task
    if args.sort:
        params.update(sort=args.sort, direction=-1)
    url = "https://huggingface.co/api/models?" + urlencode(params)
    with urlopen(url, timeout=15) as response:
        rows = json.load(response)
    if not isinstance(rows, list):
        raise ValueError("Unexpected Hub response")
    keys = ("id", "pipeline_tag", "library_name", "downloads", "createdAt", "lastModified")
    print(json.dumps([{k: row[k] for k in keys if k in row} for row in rows],
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError) as error:
        sys.exit(f"Hub lookup failed: {error}")
