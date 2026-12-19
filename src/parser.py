import argparse


def build_parser():

    parser = argparse.ArgumentParser(
        prog="stage6",
        description="Load, validate, clean and chart CSV data.",
    )   
    
    parser.add_argument(
        "file",
        type=str,
        help="Name of CSV file",
    )
    parser.add_argument(
        "--info",
        action="store_true",
        help="Print validation report"
    )
    parser.add_argument(
        "--chart",
        action="store_true",
        help="Clean data and open candlestick(s) in browser"
    )
    parser.add_argument(
        "--all",
        action="store_true",
        help="Return validation report and open candlestisk(s) in browser"
    )

    return parser

