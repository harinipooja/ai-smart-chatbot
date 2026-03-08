"""Test script for enhanced campus assistant"""
import json
import urllib.request

def test_query(query):
    body = json.dumps({'query': query}).encode('utf-8')
    req = urllib.request.Request('http://localhost:5000/ask', data=body, headers={'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req, timeout=5) as r:
            resp = r.read().decode('utf-8')
            data = json.loads(resp)
            print(f'Query: {query}')
            print(f'Answer: {data["answer"][:150]}...')
            print('---')
    except Exception as e:
        print(f'Error testing {query}: {e}')

if __name__ == '__main__':
    test_query('where is the library')
    test_query('emergency contacts')
    test_query('weather information')
    test_query('lost and found')
    test_query('building C')