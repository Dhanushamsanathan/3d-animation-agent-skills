"""Offline skill selection. No network, subprocesses, or dependency installation."""
import argparse,hashlib,json,os,shutil,sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
def verify():
    listed=set()
    for line in (ROOT/'SHA256SUMS').read_text().splitlines():
        digest,key=line.split('  ',1)
        path=ROOT/key
        if not path.is_file() or path.is_symlink() or ROOT not in path.resolve().parents or hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
            sys.exit('Missing or modified file: '+key)
        listed.add(key)
    for p in (ROOT/'skills').rglob('*'):
        if p.is_symlink() or (p.is_file() and p.relative_to(ROOT).as_posix() not in listed):
            sys.exit('Unexpected file: '+str(p))
    print('Verified',len(listed),'files')
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=['list','verify','install'])
    p.add_argument('names',nargs='*')
    p.add_argument('--dest',type=Path,help='Directory containing skill folders')
    p.add_argument('--dry-run',action='store_true')
    args=p.parse_args()
    if args.action!='list':verify()
    data=json.loads((ROOT/'catalog.json').read_text())['skills']
    if args.action=='verify':return
    if args.action=='list':
        for name,d in sorted(data.items()):
            if all(q.lower() in (name+' '+d['category']+' '+d['description']).lower() for q in args.names):
                print(name.ljust(33),d['category'])
        return
    names=list(dict.fromkeys(args.names))
    if not names:p.error('Choose at least one skill by name')
    if any(n not in data or Path(n).name!=n for n in names):p.error('Unknown name. Use the list command.')
    dest=(args.dest or Path(os.environ.get('CODEX_HOME',str(Path.home()/'.codex')))/'skills').expanduser().resolve()
    if dest==ROOT or dest==ROOT/'skills' or ROOT/'skills' in dest.parents:p.error('Install outside the source library')
    if any(n.startswith('blender-') for n in names) and 'blender-core' not in names and not (dest/'blender-core/SKILL.md').exists():names.insert(0,'blender-core')
    for n in names:
        target=dest/n
        if target.exists() or target.is_symlink():print('Existing, skipped:',target);continue
        if args.dry_run:print('Would copy:',target);continue
        shutil.copytree(ROOT/'skills'/n,target)
        print('Copied:',target)
if __name__=='__main__':main()
