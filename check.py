"""Revisit the Trellis example, without credentials, redirects or form submissions."""
import json
from pathlib import Path
from urllib.request import build_opener, HTTPRedirectHandler, Request
from urllib.error import URLError, HTTPError
from urllib.parse import urlsplit

class Direct(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None

def read(url, host, get_record=False):
    parsed = urlsplit(url)
    if parsed.scheme != 'https' or parsed.netloc != host:
        raise ValueError('Unexpected public host')
    req = Request(url, headers={'User-Agent':'JobBoardUpkeep/1.0 (manual public case verification)'})
    print(url)
    try:
        with build_opener(Direct()).open(req, timeout=20) as res:
            print('HTTP', res.status)
            if get_record:
                return json.load(res)
    except HTTPError as exc:
        print('HTTP', exc.code, exc.reason)
    except (URLError, OSError, ValueError) as exc:
        print('Unable to verify:', str(exc))
    return None

if __name__ == '__main__':
    data = json.loads(Path(__file__).with_name('record.json').read_text(encoding='utf-8'))
    case = next(row for row in data['checks'] if row['name']=='Trellis')
    print('Original observation on', data['checked'], 'UTC:', case['check'])
    print('Current public responses (redirects are reported without following them)')
    job = read(case['feed'], 'api.lever.co', True)
    if isinstance(job, dict):
        print('Current role:', job.get('text'))
        print('Current applyUrl:', job.get('applyUrl'))
        if job.get('applyUrl') != case['source']:
            print('Destination has changed. The next check is the original address only.')
    else:
        print('No readable public record today. Checking the original address separately.')
    read(case['source'], 'jobs.lever.co')
    read(case['board'], 'aitraining.jobs')
    print('Read the board entry in your browser. A response code alone cannot establish closure.')
