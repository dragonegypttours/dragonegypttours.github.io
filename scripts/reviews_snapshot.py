#!/usr/bin/env python3
"""Keep the static reviews copy inside the two reviews pages in sync with the
published reviews API. Writes nothing when the data has not changed, and exits
quietly when the API is unreachable so a bad run never empties the page."""
import html
import json
import pathlib
import sys
import urllib.request

API = 'https://dragonegypttours.com/api/reviews'
OPEN_P = '<p class="hint" style="margin-top:0" id="rv-count">'
OPEN_LIST = '<div class="rv-list" id="rv-list">'
PAGES = [
    ('reviews.html', '匿名游客', '共 {n} 条评价'),
    ('en/reviews.html', 'Anonymous visitor', '{n} reviews'),
]


def stars(n):
    n = max(0, min(5, int(n or 0)))
    return '\u2605' * n


def block(r, anon, use_en=False):
    name = html.escape(r.get('name') or anon)
    body = (r.get('comment_en') if use_en and r.get('comment_en') else r.get('comment')) or ''
    comment = html.escape(body)
    date = str(r.get('created_at') or '')[:10]
    st = stars(r.get('rating'))
    st_html = '<span class="st">' + st + '</span>' if st else ''
    when_html = '<span class="when">' + date + '</span>' if date else ''
    return ('<div class="rv"><div class="top"><span class="who">' + name
            + '</span>' + st_html + when_html + '</div><p>' + comment + '</p></div>')


def find_close_div(s, start):
    depth = 0
    k = start
    while True:
        nd = s.find('<div', k + 1)
        cd = s.find('</div>', k + 1)
        if cd == -1:
            return None
        if nd != -1 and nd < cd:
            depth += 1
            k = nd
        else:
            if depth == 0:
                return cd + len('</div>')
            depth -= 1
            k = cd


def main():
    try:
        req = urllib.request.Request(API, headers={
            'User-Agent': 'reviews-snapshot/1.0 (+https://dragonegypttours.com)',
            'Accept': 'application/json',
        })
        with urllib.request.urlopen(req, timeout=25) as resp:
            if resp.status != 200:
                print('api status', resp.status, '- leaving pages alone')
                return 0
            data = json.load(resp)
    except Exception as exc:  # noqa: BLE001
        print('api unreachable:', exc, '- leaving pages alone')
        return 0
    revs = data.get('reviews') or []
    if not revs:
        print('api returned no reviews - leaving pages alone')
        return 0

    changed = []
    for path, anon, cnt in PAGES:
        p = pathlib.Path(path)
        s = p.read_text(encoding='utf-8')
        i = s.find(OPEN_P)
        j = s.find(OPEN_LIST, i if i > -1 else 0)
        if i == -1 or j == -1:
            print(path, 'markers not found - skipped')
            continue
        close_p = s.find('>', i) + 1
        end_p = s.find('</p>', close_p)
        new = s[:close_p] + cnt.format(n=len(revs)) + s[end_p:]
        # the count text can change length, so re-locate the list after the splice
        j = new.find(OPEN_LIST, close_p)
        if j == -1:
            print(path, 'markers not found - skipped')
            continue
        k_end = find_close_div(new, j)
        if k_end is None:
            print(path, 'unbalanced list - skipped')
            continue
        inner_start = j + len(OPEN_LIST)
        use_en = path.startswith('en/')
        new = new[:inner_start] + ''.join(block(r, anon, use_en) for r in revs) + new[k_end - len('</div>'):]
        if new != s:
            p.write_text(new, encoding='utf-8')
            changed.append(path)
            print(path, 'updated')
        else:
            print(path, 'unchanged')
    if not changed:
        print('nothing to commit')
    return 0


if __name__ == '__main__':
    sys.exit(main())
