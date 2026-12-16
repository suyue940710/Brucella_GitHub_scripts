import os
import sys

from treetime import TreeTime

FRACTION = float(os.environ.get('TREETIME_CI_FRACTION', '0.95'))

_orig_get_mpr = TreeTime.get_max_posterior_region


def _get_mpr_frac(self, node, *args, **kwargs):
    # CLI 以关键字 fraction=0.9 调用；万一有位置参数也一并压掉
    kwargs.pop('fraction', None)
    args = tuple()
    return _orig_get_mpr(self, node, *args, fraction=FRACTION, **kwargs)


TreeTime.get_max_posterior_region = _get_mpr_frac


def _relabel(outdir):
    """把 dates.tsv 表头里的 '90%' 改成实际使用的分位，避免文件自相矛盾。"""
    if not outdir:
        return
    path = os.path.join(outdir, 'dates.tsv')
    if not os.path.exists(path):
        return
    with open(path, encoding='utf-8') as fh:
        lines = fh.readlines()
    if lines and '90%' in lines[0]:
        pct = int(round(FRACTION * 100))
        lines[0] = lines[0].replace('90%', '%d%%' % pct)
        with open(path, 'w', encoding='utf-8') as fh:
            fh.writelines(lines)
        print('--- dates.tsv header relabeled to %d%% max posterior region' % pct)


def _outdir_from_argv(argv):
    for i, a in enumerate(argv):
        if a == '--outdir' and i + 1 < len(argv):
            return argv[i + 1]
        if a.startswith('--outdir='):
            return a.split('=', 1)[1]
    return None


def main():
    from treetime.__main__ import main as tt_main

    rc = None
    try:
        tt_main()                       # 内部会 sys.exit()，必须接住
    except SystemExit as exc:
        rc = exc.code
    finally:
        _relabel(_outdir_from_argv(sys.argv))
    sys.exit(rc)


if __name__ == '__main__':
    main()
