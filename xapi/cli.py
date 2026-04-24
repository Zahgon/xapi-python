import xapi

import datetime
import logging
import asyncio
import click
import json
import csv
import sys
import os

class TradeCmdType(click.ParamType):
    name = "TRADE_CMD"

    def __init__(self):
        self.cmds = xapi.TradeCmd.__members__.keys()

    def convert(self, value, param, ctx):
        pass

class TradeTypeType(click.ParamType):
    name = "TRADE_TYPE"

    def __init__(self):
        self.types = xapi.TradeType.__members__.keys()

    def convert(self, value, param, ctx):
        pass

class PeriodCodeType(click.ParamType):
    name = "PERIOD_CODE"

    def __init__(self):
        self.codes = [key[7:] for key in xapi.PeriodCode.__members__.keys()] # trim "PERIOD_"

    def convert(self, value, param, ctx):
        pass

class DateTimeType(click.ParamType):
    name = 'DATETIME'

    def __init__(self):
        self.formats = [
            "<epoch timestamp>",
            "%Y-%m-%d",
            "%Y-%m-%dT%H:%M:%S",
            "%Y-%m-%d %H:%M:%S",
            "%Y-%m-%d %H:%M"
        ]

    def convert(self, value, param, ctx):
        pass

@click.group()
@click.option(
    "--credentials-file",
    "-c",
    default="",
    envvar="XAPI_CREDENTIALS_FILE",
    help="Path to XAPI credentials file. It can be provided in the XAPI_CREDENTIALS_FILE environment variable. " +
        "Default is local credentials.json or global ~/.xapi-python/credentials.json.",
)
@click.option("--account-id", "-a", help="XTB account id. Use to authenticate without a credentials file.")
@click.option("--password", "-p", help="Program will prompt for input if not provided.")
@click.option("--host", "-h", default="ws.xtb.com", help="XTB host. Default is: ws.xtb.com.")
@click.option("--type", "-t", default="real", help="Account type. Default is: real.")
@click.option("--safe", "-s", default=False, is_flag=True, help="Safe mode. Default is: false.")
@click.version_option(xapi.__version__)
@click.pass_context
def cli(ctx, credentials_file, account_id, password, host, type, safe):
    pass

def print_csv(arr):
    pass

def run(ctx, **kwds):
    pass

click.csv_option = click.option("--csv", default=False, help="Output in CSV format. Default is JSON.", is_flag=True)

@cli.command("get-all-symbols", short_help="Gets all symbols.")
@click.csv_option
@click.pass_context
def get_all_symbols(ctx, csv):
    """
    Gets all symbols.
    """
    pass

@cli.command("get-calendar", short_help="Gets the calendar information.")
@click.csv_option
@click.pass_context
def get_calendar(ctx, csv):
    """
    Gets the calendar information.
    """
    pass

@cli.command("get-chart-last-request", short_help="Gets the chart last request information.")
@click.argument("symbol")
@click.option("--start", type=DateTimeType(), default=0)
@click.option("--period", type=PeriodCodeType(), default="D1")
@click.csv_option
@click.pass_context
def get_chart_last_request(ctx, symbol, start, period, csv):
    """
    Gets the chart last request information.

    \b
    Arguments:
        SYMBOL: Symbol (e.g., EURUSD).
    """
    pass

@cli.command("get-chart-range-request", short_help="Gets the chart range request information.")
@click.argument("symbol")
@click.option("--start", type=DateTimeType(), default=0, help="Start time.")
@click.option("--end", type=DateTimeType(), default=0, help="End time.")
@click.option("--period", type=PeriodCodeType(), default="D1", help="Period code.")
@click.option("--ticks", type=int, default=0, help="Number of ticks.")
@click.csv_option
@click.pass_context
def get_chart_range_request(ctx, symbol, start, end, period, ticks, csv):
    """
    Gets the chart range request information.

    \b
    Arguments:
        SYMBOL: Symbol (e.g., EURUSD).
    """
    pass

@cli.command("get-commission-def", short_help="Gets the commission definition.")
@click.argument("symbol")
@click.option("--volume", type=float, default=0, help="Volume of the trade.")
@click.csv_option
@click.pass_context
def get_commission_def(ctx, symbol, volume, csv):
    """
    Gets the commission definition.

    \b
    Arguments:
        SYMBOL: Symbol (e.g., EURUSD).
    """
    pass

@cli.command("get-current-user-data", short_help="Gets the current user data.")
@click.csv_option
@click.pass_context
def get_current_user_data(ctx, csv):
    """
    Gets the current user data.
    """
    pass

@cli.command("get-ibs-history", short_help="Gets the IBS history.")
@click.option("--start", type=DateTimeType(), default=0, help="Start time.")
@click.option("--end", type=DateTimeType(), default=0, help="End time.")
@click.csv_option
@click.pass_context
def get_ibs_history(ctx, start, end, csv):
    """
    Gets the IBS history.
    """
    pass

@cli.command("get-margin-level", short_help="Gets the margin level.")
@click.csv_option
@click.pass_context
def get_margin_level(ctx, csv):
    """
    Gets the margin level.
    """
    pass

@cli.command("get-margin-trade", short_help="Gets the margin trade.")
@click.argument("symbol")
@click.option("--volume", type=float, default=0, help="Volume of the trade.")
@click.csv_option
@click.pass_context
def get_margin_trade(ctx, symbol, volume, csv):
    """
    Gets the margin trade.

    \b
    Arguments:
        SYMBOL: Symbol (e.g., EURUSD).
    """
    pass

@cli.command("get-news", short_help="Gets the news.")
@click.option("--start", type=DateTimeType(), default=0, help="Start time.")
@click.option("--end", type=DateTimeType(), default=0, help="End time.")
@click.csv_option
@click.pass_context
def get_news(ctx, start, end, csv):
    """
    Gets the news.
    """
    pass

@cli.command("get-profit-calculation", short_help="Gets the profit calculation.")
@click.argument("symbol")
@click.argument("cmd", type=TradeCmdType())
@click.option("--volume", type=float, default=0, help="Volume of the trade.")
@click.option("--open", type=float, default=0, help="Open price.")
@click.option("--close", type=float, default=0, help="Close price.")
@click.csv_option
@click.pass_context
def get_profit_calculation(ctx, symbol, cmd, volume, open, close, csv):
    """
    Gets the profit calculation.

    \b
    Arguments:
        SYMBOL: Symbol (e.g., EURUSD).
        CMD: Command (one of: BUY, SELL, BUY_LIMIT, SELL_LIMIT, BUY_STOP, SELL_STOP).
    """
    pass

@cli.command("get-server-time", short_help="Gets the server time.")
@click.csv_option
@click.pass_context
def get_server_time(ctx, csv):
    """
    Gets the server time.
    """
    pass

@cli.command("get-step-rules", short_help="Gets the step rules.")
@click.csv_option
@click.pass_context
def get_step_rules(ctx, csv):
    """
    Gets the step rules.
    """
    pass

@cli.command("get-symbol", short_help="Gets the symbol information.")
@click.argument("symbol")
@click.csv_option
@click.pass_context
def get_symbol(ctx, symbol, csv):
    """
    Gets the symbol information.

    \b
    Arguments:
        SYMBOL: Symbol (e.g., EURUSD).
    """
    pass

@cli.command("get-tick-prices", short_help="Gets the tick prices.")
@click.argument("symbols", nargs=-1)
@click.option("--timestamp", type=int, default=0, help="Timestamp.")
@click.option("--level", type=int, default=0, help="Level.")
@click.csv_option
@click.pass_context
def get_tick_prices(ctx, symbols, timestamp, level, csv):
    """
    Gets the tick prices.

    \b
    Arguments:
        SYMBOLS: List of symbols (e.g., EURUSD BITCOIN 11B.PL).
    """
    pass

@cli.command("get-trade-records", short_help="Gets the trade records.")
@click.argument("orders", nargs=-1, type=int)
@click.csv_option
@click.pass_context
def get_trade_records(ctx, orders, csv):
    """
    Gets the trade records.

    \b
    Arguments:
        ORDERS: List of order numbers (e.g., 123456 123457).
    """
    pass

@cli.command("get-trades", short_help="Gets the trades.")
@click.option("--opened-only", "-o", default=True, is_flag=True, help="Opened only.")
@click.csv_option
@click.pass_context
def get_trades(ctx, opened_only, csv):
    """
    Gets the trades.
    """
    pass

@cli.command("get-trades-history", short_help="Gets the trades history.")
@click.option("--start", type=DateTimeType(), default=0, help="Start time.")
@click.option("--end", type=DateTimeType(), default=0, help="End time.")
@click.csv_option
@click.pass_context
def get_trades_history(ctx, start, end, csv):
    """
    Gets the trades history.
    """
    pass

@cli.command("get-trading-hours", short_help="Gets the trading hours.")
@click.argument("symbols", nargs=-1)
@click.csv_option
@click.pass_context
def get_trading_hours(ctx, symbols, csv):
    """
    Gets the trading hours.

    \b
    Arguments:
        SYMBOLS: List of symbols (e.g., EURUSD BITCOIN 11B.PL).
    """
    pass

@cli.command("get-version", short_help="Gets the version.")
@click.csv_option
@click.pass_context
def get_version(ctx, csv):
    """
    Gets the version.
    """
    pass

@cli.command("listen-balance", short_help="Listen balance.")
@click.csv_option
@click.pass_context
def listen_balance(ctx, csv):
    """
    Listen balance.
    """
    pass

@cli.command("listen-candles", short_help="Listen candles.")
@click.argument("symbol")
@click.csv_option
@click.pass_context
def listen_candles(ctx, symbol, csv):
    """
    Listen candles.

    \b
    Arguments:
        SYMBOL: Symbol (e.g., EURUSD).
    """
    pass

@cli.command("listen-news", short_help="Listen news.")
@click.csv_option
@click.pass_context
def listen_news(ctx, csv):
    """
    Listen news.
    """
    pass

@cli.command("listen-profits", short_help="Listen profits.")
@click.csv_option
@click.pass_context
def listen_profits(ctx, csv):
    """
    Listen profits.
    """
    pass

@cli.command("listen-tick-prices", short_help="Listen tick prices.")
@click.argument("symbol")
@click.option("--min-arrival-time", type=int, default=0, help="Minimum arrival time.")
@click.option("--max-level", type=int, default=2, help="Maximum level. Default is 2.")
@click.csv_option
@click.pass_context
def listen_tick_prices(ctx, symbol, min_arrival_time, max_level, csv):
    """
    Listen tick prices.

    \b
    Arguments:
        SYMBOL: Symbol (e.g., EURUSD).
    """
    pass

@cli.command("listen-trades", short_help="Listen trades.")
@click.csv_option
@click.pass_context
def listen_trades(ctx, csv):
    """
    Listen trades.
    """
    pass

@cli.command("listen-trade-status", short_help="Listen trade status.")
@click.csv_option
@click.pass_context
def listen_trade_status(ctx, csv):
    """
    Listen trade status.
    """
    pass

@cli.command("trade-transaction", short_help="Trade transaction.")
@click.argument("symbol")
@click.argument("cmd", type=TradeCmdType())
@click.argument("type", type=TradeTypeType())
@click.option("--price", type=float, default=0, help="Price of the trade.")
@click.option("--volume", type=float, default=0, help="Volume of the trade.")
@click.option("--sl", type=float, default=0, help="Stop loss value.")
@click.option("--tp", type=float, default=0, help="Take profit value.")
@click.option("--order", type=int, default=0, help="Order number.")
@click.option("--expiration", type=DateTimeType(), default=0, help="Expiration date and time.")
@click.option("--offset", type=int, default=0, help="Offset value.")
@click.option("--custom-comment", default="", help="Custom comment for the trade.")
@click.csv_option
@click.pass_context
def trade_transaction(ctx, symbol, cmd, type, price, volume, sl, tp, order, expiration, offset, custom_comment, csv):
    """
    Trade transaction.

    \b
    Arguments:
        SYMBOL: Symbol (e.g., EURUSD).
        CMD: Command (one of: BUY, SELL, BUY_LIMIT, SELL_LIMIT, BUY_STOP, SELL_STOP).
        TYPE: Type (one of: OPEN, CLOSE, MODIFY, DELETE).

    \b
    Examples:
        xapi trade-transaction 4MS.PL BUY_LIMIT OPEN --price 1.12 --volume 1
        xapi trade-transaction 4MS.PL SELL_LIMIT OPEN --price 1.12 --volume 1
        xapi trade-transaction 4MS.PL SELL_LIMIT MODIFY --order 123456 --price 1.13 --volume 1
        xapi trade-transaction 4MS.PL SELL_LIMIT DELETE --order 123456
    """
    pass
