import re
import sys
from pathlib import Path

import argparse
import db
import core

def build_parser():
    parser = argparse.ArgumentParser(prog="save")
    parser.add_argument("--db", default=str(db.DEFAULT_DB), help="path to the database file")
    subparser = parser.add_subparsers(dest="command", required=True,help='subcommand help')

    add_parser = subparser.add_parser('add',help="write save add --")
    add_parser.add_argument("name")
    add_parser.add_argument("--category", required=True)

    delete_parser = subparser.add_parser('delete',help="write save delete --")
    delete_parser.add_argument("id", type=int, help="the id shown by 'list'")

    delete_all_parser = subparser.add_parser('delete-all', help="delete every record")
    delete_all_parser.add_argument("--yes", action="store_true", help="skip the confirmation prompt")

    list_parser = subparser.add_parser('list',help="list record -- ")
    list_parser.add_argument('--status',choices=core.STATUSES)
    list_parser.add_argument("--category")
    list_parser.add_argument("--search", help="match part of the name")

    teach_parser = subparser.add_parser('teach', help="show how to use each command")
    teach_parser.add_argument("topic", nargs="?", help="a command name, e.g. add")

    export_parser = subparser.add_parser('export', help="export records to a CSV file")
    export_parser.add_argument("path", help="CSV file to write")
    export_parser.add_argument("--status", choices=core.STATUSES)
    export_parser.add_argument("--category")

    for name, help_text in (("activate", "mark a record active"), ("deactivate", "mark a record inactive")):
        status = subparser.add_parser(name, help=help_text)
        status.add_argument("id", type=int, help="the id shown by 'list'")

    return parser

def run(args,conn):
    if args.command == "add":
        save = core.add_record(conn,args.name,args.category)
        print(f"added #{save}: {args.name} , {args.category}")
    elif args.command == "delete":
        core.delete(conn, args.id)
        print(f"deleted #{args.id}")
    elif args.command in ("activate", "deactivate"):
        if args.command == "activate" :
            status = "active" 
        else :
            status = "inactive"
        core.set_status(conn, args.id, status)
        print(f"#{args.id} is now {status}")
    elif args.command == "delete-all":
        if not args.yes and input("Delete ALL records? type 'yes' to confirm: ").strip().lower() != "yes":
            print("cancelled")
            return 1
        print(f"deleted {core.delete_all(conn)} records")
    elif args.command == "export":
        rows = core.list_records(conn, args.status, args.category)
        core.export_csv(rows, args.path)
        print(f"exported {len(rows)} records to {args.path}")
    elif args.command == "list":
        rows = core.list_records(conn, args.status, args.category, args.search)
        if not rows:
            print("no records found")
        for r in rows:
            print(f"{r['id']:<5} {r['name']:<25} {r['category']:<15} {r['status']:<10} {r['create_at']}")

def teach(topic=None):
    text = (Path(__file__).parent / "GUIDE.md").read_text(encoding="utf-8")
    if not topic:
        print(text)
        return 0
    # sections look like "1. add - create a record" and end at the next blank-line + number
    sections = re.split(r"\n(?=\d+\. )", text)
    for sec in sections:
        m = re.match(r"\d+\. (\S+)", sec)
        if m and topic.lower() in re.split(r"\s*/\s*", sec.split(" - ")[0].split(". ", 1)[1].strip()):
            print(sec.strip())
            return 0
    print(f"error: no guide for '{topic}'", file=sys.stderr)
    return 1

def main(argv=None):
    args = build_parser().parse_args(argv)
    if args.command == "teach":
        return teach(args.topic)
    conn = db.connect(args.db)
    try:
        return run(args, conn)
    except core.RegisterError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    finally:
        conn.close()

if __name__ == "__main__":
    sys.exit(main())
