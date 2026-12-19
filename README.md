# Stage_6

A CLI tool that loads stock market data from CSV, validates it
(NaN counts, missing dates, date range), cleans it, and makes
Plotly candlestick charts.


# Requirements

    Python > 3.10


# Installation (Linux)

    1) git clone https://github.com/Zakharik-Students/Stage_6.git
    2) cd Stage_6
    3) python3 -m venv my-env
    4) source my-env/bin/activate
    5) pip install -r requirements.txt


# Progect structure

    data/
        sample.csv
    src/
        __init__.py
        config.py          "consist path, columns_name and other"
        loader.py          ".csv -> DataFrame"
        validator.py       "inspect and report"
        cleaner.py         "fill Nans, duplicated, sort"
        chart.py           "plotly candlestick"
        cli.py             "argparse CLI entry"
        parser.py
    main.py                "thin wrapper -> calls csl.main"
    requirements.txt
    README.md
    .gitignore


# Instruction

    1) move your .csv file into Stage_6/data/
    2) cd Stage_6/
    3) python3 main.py yourfilename.csv --info    # get report about your data
    4) python3 main.py yourfilename.csv --chart   # clear data and show candlesticks
    5) python3 main.py yourfilename.csv --all     # get report, clear and show data
