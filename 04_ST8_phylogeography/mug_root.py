#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Extract the ROOT ancestral-state posterior from mugration outdir(s).

Because treetime mugration renumbers internal nodes, the root is identified
by TRAVERSAL POSITION (index 0), not by node name.
"""
import sys
import os
import re
import csv
from collections import Counter

COMMENT = re.compile(r'\[&([^\]]*)\]')


class Node:
    __slots__ = ('name', 'bl', 'state', 'children')

    def __init__(self):
        self.name = ''
        self.bl = 0.0
        self.state = None
        self.children = []


def extract_newick(path):
    text = open(path, encoding='utf8').read()
    m = re.search(r'Tree\s+[^=\s]+\s*=\s*(.+?);\s*(?:End|$)', text, re.S)
    return m.group(1).strip() if m else ''


def parse(t):
    pos = [0]
    n = len(t)

    def read_token():
        start = pos[0]
        while pos[0] < n and t[pos[0]] not in ',();':
            if t[pos[0]] == '[':
                depth = 0
                while pos[0] < n:
                    if t[pos[0]] == '[':
                        depth += 1
                    elif t[pos[0]] == ']':
                        depth -= 1
                        if depth == 0:
                            pos[0] += 1
                            break
                    pos[0] += 1
                continue
            pos[0] += 1
        raw = t[start:pos[0]]
        state = None
        cm = COMMENT.search(raw)
        if cm:
            sm = re.search(r'location\s*=\s*"([^"]*)"', cm.group(1))
            if sm:
                state = sm.group(1)
            raw = COMMENT.sub('', raw)
        label, bl = raw, 0.0
        if ':' in raw:
            label, _, bls = raw.rpartition(':')
            try:
                bl = float(bls)
            except ValueError:
                bl = 0.0
        return label.strip(), bl, state

    def node():
        nd = Node()
        if pos[0] < n and t[pos[0]] == '(':
            pos[0] += 1
            while True:
                ch = node()
                nd.children.append(ch)
                if pos[0] < n and t[pos[0]] == ',':
                    pos[0] += 1
                    continue
                if pos[0] < n and t[pos[0]] == ')':
                    pos[0] += 1
                    break
                break
            nd.name, nd.bl, nd.state = read_token()
        else:
            nd.name, nd.bl, nd.state = read_token()
        return nd

    return node()


def count_tips(root):
    n = 0
    stack = [root]
    while stack:
        x = stack.pop()
        if x.children:
            stack.extend(x.children)
        else:
            n += 1
    return n


def read_conf(path):
    with open(path, encoding='utf8') as fh:
        hdr = [x.strip() for x in fh.readline().rstrip('\n').split(',')][1:]
        rows = {}
        order = []
        for line in fh:
            f = [x.strip() for x in line.rstrip('\n').split(',')]
            vals = {}
            for i, c in enumerate(hdr):
                try:
                    vals[c] = float(f[i + 1])
                except (ValueError, IndexError):
                    pass
            rows[f[0]] = vals
            order.append(f[0])
    return rows, order


def state_map(gtr):
    mp = {}
    inmap = False
    for line in open(gtr, encoding='utf8'):
        if line.startswith('Character to attribute mapping'):
            inmap = True
            continue
        if inmap:
            if not line.strip():
                break
            mm = re.match(r'^\s*(\S)\s*:\s*(.+?)\s*$', line)
            if mm:
                mp[mm.group(1)] = mm.group(2)
    return mp


def root_state(outdir):
    tree = os.path.join(outdir, 'annotated_tree.nexus')
    conf = os.path.join(outdir, 'confidence.csv')
    gtr = os.path.join(outdir, 'GTR.txt')
    if not (os.path.exists(tree) and os.path.exists(conf)):
        return None
    root = parse(extract_newick(tree))
    rows, order = read_conf(conf)
    key = root.name if root.name in rows else order[0]
    mp = state_map(gtr) if os.path.exists(gtr) else {}
    decoded = {mp.get(k, k): v for k, v in rows[key].items()}
    top = sorted(decoded.items(), key=lambda x: -x[1])[:5]
    return {
        'outdir': os.path.basename(os.path.normpath(outdir)),
        'root_name': key,
        'tree_state': root.state,
        'n_tips': count_tips(root),
        'n_states': len(decoded),
        'map_state': top[0][0],
        'map_p': top[0][1],
        'india_p': decoded.get('India', 0.0),
        'china_p': decoded.get('China', 0.0),
        'second_state': top[1][0] if len(top) > 1 else '',
        'second_p': top[1][1] if len(top) > 1 else 0.0,
        'top': top,
    }


def main():
    dirs = sys.argv[1:]
    res = []
    for d in dirs:
        r = root_state(d)
        if r is None:
            print('%-16s MISSING' % d)
            continue
        res.append(r)
        print('%-14s tips=%3d st=%2d  MAP=%-12s %.3f | India %.3f | China %.3f | 2nd %s %.3f'
              % (r['outdir'], r['n_tips'], r['n_states'], r['map_state'], r['map_p'],
                 r['india_p'], r['china_p'], r['second_state'], r['second_p']))
    if not res:
        return
    with open('root_posterior_summary.csv', 'w', newline='', encoding='utf8') as fh:
        w = csv.writer(fh)
        w.writerow(['outdir', 'n_tips', 'n_states', 'root_MAP', 'MAP_p',
                    'P_India', 'P_China', 'second_state', 'second_p'])
        for r in res:
            w.writerow([r['outdir'], r['n_tips'], r['n_states'], r['map_state'],
                        round(r['map_p'], 4), round(r['india_p'], 4), round(r['china_p'], 4),
                        r['second_state'], round(r['second_p'], 4)])
    maps = Counter(r['map_state'] for r in res)
    ind = sorted(r['india_p'] for r in res)
    print('\nroot MAP across %d runs: %s' % (len(res), dict(maps)))
    print('P(India) at root: min %.3f  median %.3f  max %.3f' % (ind[0], ind[len(ind) // 2], ind[-1]))
    n_ind_map = sum(1 for r in res if r['map_state'] == 'India')
    print('runs with India as root MAP: %d/%d' % (n_ind_map, len(res)))


if __name__ == '__main__':
    main()
