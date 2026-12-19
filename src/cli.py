import sys
from src.parser import build_parser
from pathlib import Path
from src.loader import load_data
from src.validator import validate
from src.cleaner import clear_data
from src.chart import show_all


def run_info(data):
    info = validate(data)
    print(info)

def run_chart(data):
    data = clear_data(data)
    show_all(data)


def main(argv=None):
    
    parser = build_parser()
    args = parser.parse_args(argv)

    # Load csv file
    try:
        data = load_data(args.file)
    except(FileNotFoundError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1                         # Error

    try:
        if args.info:
            run_info(data)
        elif args.chart:
            run_chart(data)
        elif args.all:
            run_info(data)
            print()
            run_chart(data)
    except (ValueError, KeyError) as exc:
        print(f"Error {exc}", file=sys.stderr)
        return 1

    return 0














