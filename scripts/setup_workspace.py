"""Builds the work folder that the scripts expect.

  python setup_workspace.py C:\\SMRPG        (any folder you like; it is created)

The scripts were written for one work folder with a sub-folder per test. This repository keeps each file once,
sorted by topic. This program copies every file to its place in the work folder (WORKSPACE.tsv lists the places)
and writes your folder into the scripts instead of C:\\SMRPG. It never overwrites a file that you changed, unless you add --force.
You still have to add the game, the emulator and the save files yourself: see README.md.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    args = [a for a in sys.argv[1:] if a != '--force']; force = '--force' in sys.argv
    if len(args) != 1: print(__doc__); return 1
    dest = os.path.abspath(args[0]); back = dest.replace('/', '\\'); fwd = dest.replace('\\', '/')
    msys = '/' + fwd[0].lower() + fwd[2:] if fwd[1:2] == ':' else fwd
    swaps = [('C:\\\\SMRPG', back.replace('\\', '\\\\') if os.name == 'nt' else fwd), ('C:\\SMRPG', back if os.name == 'nt' else fwd), ('C:/SMRPG', fwd), ('/c/SMRPG', msys)]
    new = kept = 0
    for line in open(os.path.join(HERE, 'WORKSPACE.tsv'), encoding='utf8').read().split('\n')[1:]:
        if not line: continue
        src, place = line.split('\t'); text = open(os.path.join(HERE, src), encoding='utf8').read()
        for a, b in swaps: text = text.replace(a, b)
        to = os.path.join(dest, *place.split('/')); os.makedirs(os.path.dirname(to), exist_ok=True)
        if os.path.exists(to) and not force and open(to, encoding='utf8', errors='replace').read() != text: kept += 1; print('kept your version:', to); continue
        with open(to, 'w', encoding='utf8', newline='\n') as f: f.write(text)
        new += 1
    print(new, 'files written to', dest, '|', kept, 'left as they were')
    return 0

if __name__ == '__main__': sys.exit(main())
