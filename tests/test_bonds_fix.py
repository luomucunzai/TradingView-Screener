import pytest
from tradingview_screener.query import Query

def test_set_markets_list_fix():
    q = Query().set_markets(['bonds'])
    assert q.url == 'https://scanner.tradingview.com/bonds/scan'
    assert q.query['markets'] == ['bonds']

def test_clear_sort():
    q = Query()
    assert 'sort' in q.query
    q.clear_sort()
    assert 'sort' not in q.query

def test_clear_columns():
    q = Query()
    assert q.query['columns'] == ['name', 'close', 'volume', 'market_cap_basic']
    q.clear_columns()
    assert q.query['columns'] == []

def test_bonds_query_with_fixes():
    # This test actually performs a web request, similar to other tests in test_query.py
    n, df = (Query()
             .set_markets('bonds')
             .select('name', 'close')
             .clear_sort()
             .get_scanner_data())
    assert n > 0
    assert list(df.columns) == ['ticker', 'name', 'close']
    assert not df.empty

def test_bonds_query_with_order_by():
    n, df = (Query()
             .set_markets('bonds')
             .select('name', 'close')
             .order_by('name', ascending=True)
             .get_scanner_data())
    assert n > 0
    assert df['name'].is_monotonic_increasing
