#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Count state transitions on a treetime mugration annotated tree.

Parses the NEXUS tree produced by `treetime mugration` (nodes carry
[&location="X"] comments), assigns each node its MAP state, and counts
directed transitions parent -> child.

Outputs:
  1) transitions.csv        from,to,n_branches,total_branch_length
  2) transitions_by_pair    symmetric summary (both directions merged)
  3) root / internal node MAP state summary
"""
import sys
import re
import csv
from collections import defaultdict

path = sys.argv[1] if len(sys.argv) > 1 else 'mug_bif/annotated_tree.nexus'
out_prefix = sys.argv[2] if len(sys.argv) > 2 else 'mug_bif/transitions'

text = open(path, encoding='utf8').read()
m = re.search(r'Tree\s+[^=\s]+\s*=\s*(.+?);\s*(?:End|$)', text, re.S)
if not m:
    sys.exit('cannot locate Tree statement')
s = m.group(1).strip()

COMMENT = re.compile(r'\[&([^\]]*)\]')


class Node:
    __slots__ = ('name', 'bl', 'state', 'children', 'parent')

    def __init__(self):
        self.name = ''
        self.bl = 0.0
        self.state = None
        self.children = []
        self.parent = None


def parse(t):
    """Recursive-descent Newick parser tolerant of [&...] comments."""
    pos = [0]
    n = len(t)

    def read_token():
        # returns (label, branch_length, state)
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
                ch.parent = nd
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


root = parse(s)

nodes = []
stack = [root]
while stack:
    x = stack.pop()
    nodes.append(x)
    stack.extend(x.children)

tips = [x for x in nodes if not x.children]
internal = [x for x in nodes if x.children]
print('parsed: %d nodes (%d tips, %d internal)' % (len(nodes), len(tips), len(internal)))
print('root: name=%s state=%s  children=%d' % (root.name or '(unnamed)', root.state, len(root.children)))

missing = [x for x in nodes if x.state is None]
print('nodes without state: %d' % len(missing))
if missing:
    print('  e.g. %s' % [x.name for x in missing[:5]])

pairs = defaultdict(lambda: [0, 0.0])
for x in nodes:
    if x.parent is None:
        continue
    a, b = x.parent.state, x.state
    if a is None or b is None:
        continue
    if a != b:
        pairs[(a, b)][0] += 1
        pairs[(a, b)][1] += x.bl if x.bl and x.bl > 0 else 0.0

rows = sorted(((a, b, v[0], v[1]) for (a, b), v in pairs.items()), key=lambda r: -r[2])
with open(out_prefix + '.csv', 'w', newline='', encoding='utf8') as fh:
    w = csv.writer(fh)
    w.writerow(['from', 'to', 'n_branches', 'total_branch_length_years'])
    for r in rows:
        w.writerow([r[0], r[1], r[2], round(r[3], 3)])

total = sum(r[2] for r in rows)
print('\ntotal branches with a state change: %d  (distinct directed pairs: %d)' % (total, len(rows)))
print('\nTop 20 directed transitions:')
print('%-16s -> %-16s %6s %12s' % ('from', 'to', 'n', 'sum_branchlen'))
for a, b, c, bl in rows[:20]:
    print('%-16s -> %-16s %6d %12.1f' % (a, b, c, bl))

# symmetric merge
sym = defaultdict(int)
for a, b, c, _ in rows:
    sym[tuple(sorted((a, b)))] += c
print('\nTop 12 undirected country pairs (both directions merged):')
for (a, b), c in sorted(sym.items(), key=lambda x: -x[1])[:12]:
    print('   %-16s -- %-16s %d' % (a, b, c))

# states over internal nodes
cnt = defaultdict(int)
for x in internal:
    if x.state:
        cnt[x.state] += 1
print('\nMAP state over %d internal nodes (top 10):' % len(internal))
for k, v in sorted(cnt.items(), key=lambda x: -x[1])[:10]:
    print('   %-16s %d' % (k, v))
