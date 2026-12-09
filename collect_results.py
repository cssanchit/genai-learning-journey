"""Collect untrusted JSON from public student repositories; never run their code."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import re
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen
from check_progress import parse_report


def clean(value):
    return str(value).replace('|', '\\|').replace('\n', ' ').replace('\r', ' ').replace('<', '&lt;').replace('>', '&gt;')[:600]


def collect(roster):
    rows = []
    for student in roster:
        name, repo, branch = student['id'], student['repo'], student.get('branch', 'main')
        week = student.get('last_exercise', student.get('expected_week'))
        prefix = 'exercise' if 'last_exercise' in student else 'week'
        if not isinstance(name, str) or not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', repo) or not isinstance(branch, str) or not branch or type(week) is not int or not 1 <= week <= 12:
            raise ValueError('Invalid roster entry: use id, owner/repo, branch, last_exercise (1–12)')
        journal = 'submissions'
        if 'alias' in student:
            alias = student['alias']
            if not isinstance(alias, str) or not re.fullmatch(r'[A-Za-z0-9_-]+', alias):
                raise ValueError('Use letters, digits, underscores or hyphens for alias')
            journal = f'students/{alias}'
        for n in range(1, week + 1):
            url = f'https://raw.githubusercontent.com/{repo}/{quote(branch, safe="")}/{journal}/{prefix}-{n:02}.json'
            data = None
            try:
                with urlopen(Request(url, headers={'User-Agent': 'training-results-collector'}), timeout=15) as response:
                    content = response.read(100001)
                    if len(content) > 100000:
                        status = 'invalid: file too large'
                    else:
                        status, data = parse_report(content.decode('utf-8'), n)
            except HTTPError as exc:
                status = 'no entry or inaccessible (404)' if exc.code == 404 else f'unreachable (HTTP {exc.code})'
            except (URLError, TimeoutError, UnicodeError, OSError) as exc:
                status = f'unreachable ({type(exc).__name__})'
            results = json.dumps(data.get('results', {}), ensure_ascii=False) if isinstance(data, dict) else ''
            intuition = data.get('intuition', '') if isinstance(data, dict) else ''
            rows.append((name, n, status, results, intuition))
    return rows


def render(rows):
    lines = ['# Student progress', '', 'Collected: ' + datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC'), '', 'Learners share these notes voluntarily; the status and results are self-reported. A missing entry is not a judgment.', '', '| Student | Exercise | Status | Reported results | Intuition excerpt |', '|---|---:|---|---|---|']
    lines.extend('| ' + ' | '.join(clean(x) for x in row) + ' |' for row in rows)
    return '\n'.join(lines) + '\n'


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--roster', required=True)
    p.add_argument('--output', default='progress.md')
    args = p.parse_args()
    roster = json.loads(Path(args.roster).read_text(encoding='utf-8'))
    if not isinstance(roster, list):
        p.error('roster must be a JSON array')
    report = render(collect(roster))
    Path(args.output).write_text(report, encoding='utf-8')
    print(f'Wrote {args.output}')

if __name__ == '__main__':
    main()
