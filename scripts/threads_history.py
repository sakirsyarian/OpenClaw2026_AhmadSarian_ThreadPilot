#!/usr/bin/env python3
import argparse, json, re, sys
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DIR = ROOT / 'memory' / 'threads-history'
TS_RE = re.compile(r'^(\d{4}-\d{2}-\d{2})\s+(\d{2}:\d{2})\s+WIB$')
FIELDS = ['timestamp', 'theme', 'angle', 'hook', 'keywords', 'scheduleId', 'postId']


def parse_wib_timestamp(ts: str) -> datetime:
    m = TS_RE.match(ts or '')
    if not m:
        raise ValueError('timestamp must use format YYYY-MM-DD HH:mm WIB')
    return datetime.strptime(m.group(1) + ' ' + m.group(2), '%Y-%m-%d %H:%M')


def week_range(dt: datetime):
    start = dt.date() - timedelta(days=dt.weekday())  # Monday
    end = start + timedelta(days=6)
    return start.isoformat(), end.isoformat()


def clean_post(post: dict) -> dict:
    out = {}
    required = ['timestamp', 'theme', 'angle', 'hook', 'keywords']
    missing = [k for k in required if k not in post or post[k] in (None, '')]
    if missing:
        raise ValueError('missing required field(s): ' + ', '.join(missing))
    if not isinstance(post.get('keywords'), list):
        raise ValueError('keywords must be a list')
    parse_wib_timestamp(post['timestamp'])
    for k in FIELDS:
        if k in post and post[k] not in (None, ''):
            out[k] = post[k]
    return out


def dedupe_key(post: dict):
    sid = post.get('scheduleId') or ''
    pid = post.get('postId') or ''
    hook = post.get('hook') or ''
    ts = post.get('timestamp') or ''
    return (sid, pid, hook, ts)


def update_history(post: dict, out_dir: Path = DEFAULT_DIR):
    post = clean_post(post)
    dt = parse_wib_timestamp(post['timestamp'])
    week_start, week_end = week_range(dt)
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / f'{week_start}_to_{week_end}.json'

    if path.exists():
        data = json.loads(path.read_text())
    else:
        data = {'weekStart': week_start, 'weekEnd': week_end, 'posts': []}

    if data.get('weekStart') != week_start or data.get('weekEnd') != week_end:
        raise ValueError(f'week range mismatch in {path}')
    posts = data.setdefault('posts', [])
    keys = {dedupe_key(p) for p in posts}
    status = 'unchanged_duplicate'
    if dedupe_key(post) not in keys:
        posts.append(post)
        posts.sort(key=lambda p: parse_wib_timestamp(p['timestamp']))
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')
        status = 'updated'
    return {'status': status, 'file': str(path.relative_to(ROOT)), 'postsCount': len(posts)}


def main():
    ap = argparse.ArgumentParser(description='Append compact Threads/Repliz post metadata to Monday-Sunday weekly history JSON.')
    ap.add_argument('--input', '-i', help='JSON file containing one post object')
    ap.add_argument('--out-dir', default=str(DEFAULT_DIR), help='Output directory')
    args = ap.parse_args()
    raw = Path(args.input).read_text() if args.input else sys.stdin.read()
    post = json.loads(raw)
    result = update_history(post, Path(args.out_dir))
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
