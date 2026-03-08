"""Quick test script for the demo backend (no external deps).
Usage: python test_backend.py
"""
import json
import sys
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

URL = 'http://localhost:5000/ask'

def test(query='library hours'):
    body = json.dumps({'query': query}).encode('utf-8')
    req = Request(URL, data=body, headers={'Content-Type': 'application/json'})
    try:
        with urlopen(req, timeout=5) as r:
            resp = r.read().decode('utf-8')
            print('Response:', resp)
    except HTTPError as e:
        print('HTTP Error:', e.code, e.reason)
        sys.exit(2)
    except URLError as e:
        print('Connection error:', e.reason)
        sys.exit(3)

if __name__ == '__main__':
    test()
