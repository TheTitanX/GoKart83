"""Restricted source model for GoKart CE tests. Does not emulate TI-OS."""
import re
from hashlib import sha1, sha256
from random import Random

import ce
import compat


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def verify_files():
    for path, blob in [('tools/gokart_codec.py', '7500049d0710c332fb665041ef1560fbe84b8ae6'),
                       ('src/GOKART.tibasic', '8b058704b92bc0416467784f030c296523d8f065'),
                       ('GOKART.83p', '9c63526b8e07b946741d114a342fb76663ebe091')]:
        data = (ce.ROOT.parent / path).read_bytes()
        require(sha1(b'blob %d\0' % len(data) + data).hexdigest() == blob, path)
    s = (ce.ROOT.parent / 'src/GOKART.tibasic').read_text(encoding='utf-8')
    require(ce.original.rebuild(data, s) == data, 'v83.2 rebuild')
    for binary in sorted(ce.ROOT.glob('*/*.8xp')):
        source = (binary.with_suffix('.tibasic') if binary.parent.name == 'compat'
                  else ce.ROOT / 'src' / (binary.stem + '.tibasic'))
        s = source.read_text(encoding='utf-8')
        b = binary.read_bytes()
        ce.verify(b, binary.stem, s)
        for pos in (0, 53, 55, 57, 59, 60, 68, 69, 70, 72, 74, -1):
            bad = bytearray(b)
            bad[pos] ^= 1
            try:
                ce.verify(bytes(bad), binary.stem, s)
            except ValueError:
                continue
            raise ValueError(f'Corruption accepted at {pos} in {binary}')
        print(binary.parent.name, binary.name, len(b), b[-2:][::-1].hex().upper(), 'OK')


def tokenize(source):
    statements = []
    for line in source.splitlines():
        # Only split statement separators outside of quoted road strings.
        require(line.count('"') % 2 == 0, line)
        statements.extend(re.split(r':(?=(?:[^"]*"[^"]*")*[^"]*$)', line))
    endings, branches, labels, stack = {}, {}, {}, []
    for i, op in enumerate(statements):
        if op.startswith('Lbl '):
            require(op[4:] not in labels, op)
            labels[op[4:]] = i
        if op.startswith(('For(', 'While ')) or op == 'Then':
            stack.append(i)
        if op == 'Else':
            require(statements[stack[-1]] == 'Then', i)
            branches[stack[-1]] = i
        if op == 'End':
            start = stack.pop()
            endings[start] = i
            endings[i] = start
            if start in branches:
                endings[branches[start]] = i
    require(not stack, stack)
    return statements, endings, branches, labels


def number(s, v):
    if s == 'G*1000':
        return v['G'] * 1000
    if s.startswith('fPart('):
        a,b = s[6:-1].split('/')
        return (number(a,v) % int(b)) / int(b)
    if s.startswith('⁻'):
        return -int(s[1:])
    if s.isdigit():
        return int(s)
    if len(s) == 1:
        return v[s]
    require(s[1] in '+-' and s[2:].isdigit(), s)
    return v[s[0]] + (1 if s[1] == '+' else -1)*int(s[2:])


def condition(expr, v):
    for comparison in expr.split(' and '):
        a, op, b = re.split('([=<>≤≥≠])', comparison)
        l, r = number(a, v), number(b, v)
        if not {'=': l==r, '<': l<r, '>': l>r, '≤': l<=r, '≥': l>=r, '≠': l!=r}[op]:
            return False
    return True


def check_road(screen, mode, v, offset):
    # Check the whole new row, including the cells outside the moving walls.
    wide = mode == 4
    st = v['F'] // 1000 + 1
    width = 26 if wide else 16
    field = str(st).ljust(width, '-') if v['F'] % 1000 == 0 else ' '*width
    left = v['B'] - offset - 1
    walls = ':    :'
    field = field[:left] + walls + field[left+len(walls):]
    expected = field if wide else ' '*5 + field + ' '*5
    require(screen[-1] == expected, ('road',mode,v['F'],screen[-1],expected))
    require(sum(any(c.isdigit() for c in row) for row in screen) <= 1,
            ('duplicate stage', mode, v['F'], screen))


def check_result(screen, mode, v):
    stats = ['SCORE:'+str(v['F']), 'STAGE:'+str(v['G']),
             'CLASS:'+['50CC','100CC','150CC','CE TURBO'][mode-1]]
    require(screen[-8:-5] == [(' '*5+stat).ljust(26) for stat in stats],screen)
    grid = screen[:-1] if mode==4 and v['F']<=1000 else screen
    require(all(not (row[:5]+row[21:]).strip() for row in grid),screen)
    require(screen[-5].isspace(), screen)
    require(screen[-4].strip()=='GOKART CE V2.2' and screen[-3].strip()=='BY MIKE BRUNNER',screen)
    if mode==4 and v['F']<=1000:
        require(screen[-2].isspace(), screen)
        require(screen[-1]=='   BACK AFTER 28 YEARS!   ',screen)
    elif mode>=3 and v['F']>5000:
        require(screen[-2].strip()=='IN CLASS, HUH?',screen)
    else:
        require(screen[-2].isspace(),screen)
    for row in screen[-4:]:
        if row.strip():
            require(len(row.rstrip()) - len(row.lstrip()) in (0,1), ('alignment',row))


def run(code, mode, edge=0, final=None, bottom=9, retain=True, seed=None, trace=None):
    # Race on a straight course or follow the road to a lateral extreme.
    ops, ends, branches, labels = code
    # Accept T08's grid-relative columns for comparison with the new absolute ones.
    offset = 5 if mode != 4 and '13→A' in ops and '8→A' not in ops else 0
    rng = Random(seed) if seed is not None else None
    def record(*event):
        if trace is not None:
            trace.update((repr(event)+'\n').encode('utf-8'))
    screen = [' '*26]*bottom
    v, loops = {}, {}
    pc = 0
    messages, waits, rescue = [], [], []
    chosen = playing = results = False
    for _ in range(50000):
        op = ops[pc]
        i = pc
        pc += 1
        if op.startswith('Menu('):
            options = re.findall(r'"([^"]+)",(\d)', op)
            require([x for x,_ in options] == ['50CC','100CC','150CC','CE TURBO'], options)
            pc = labels[options[mode-1][1]]
            chosen = True
        elif op.startswith('Goto '):
            pc = labels[op[5:]]
        elif op.startswith('While '):
            playing = condition(op[6:], v)
            if not playing:
                pc = ends[i]+1
        elif op.startswith('If '):
            if not condition(op[3:], v):
                pc = branches.get(pc, ends[pc])+1 if ops[pc]=='Then' else pc+1
        elif op=='Else':
            pc=ends[i]+1
        elif op.startswith('For('):
            values = op[4:].rstrip(')').split(',')
            key=values[0]
            start, stop, step = [number(x,v) for x in (values[1:]+['1'])[:3]]
            v[key]=start
            loops[i]=(key,stop,step)
            if (start-stop)*step>0:
                pc=ends[i]+1
        elif op=='End':
            begin=ends[i]
            if ops[begin].startswith('While '):
                pc=begin
            elif ops[begin].startswith('For('):
                key,stop,step=loops[begin]
                v[key]+=step
                if (v[key]-stop)*step<=0:
                    pc=begin+1
        elif op.startswith('Output('):
            y,x,item = op[7:].split(',',2)
            if item.endswith(')'):
                item=item[:-1]
            y,x=number(y,v),number(x,v)
            val=item[1:-1] if item.startswith('"') else str(v[item])
            require(1<=y<=bottom and 1<=x<=27-len(val), (mode,op,x,y,val))
            if mode==4 and results and v['F']<=1000 and y==bottom:
                require(x==4 and val=='BACK AFTER 28 YEARS!', op)
            elif mode!=4 or results:
                require(bottom-7<=y<=bottom and 6<=x<=22-len(val), (mode,op,x,y,val))
            # Compare with T08's trace using the original version digit only.
            # check_result independently requires the actual v2.2 banner.
            trace_val = 'GOKART CE V2.1' if results and val == 'GOKART CE V2.2' else val
            record('output',y,x,trace_val)
            line=screen[y-1]
            screen[y-1]=line[:x-1]+val+line[x-1+len(val):]
            if '[+' in val:
                require(val in (' [+b','[+b'),val)
                rescue.append(x)
            if results and y==bottom:
                messages.append(val)
        elif op.startswith('Disp '):
            record(op)
            require(set(op[5:].split(','))=={'""'},op)
            for _ in op[5:].split(','):
                # Model both a clean new line and a copy of the previous line.
                screen=screen[1:]+[screen[-1] if retain else ' '*26]
            if playing and bottom==9 and mode!=4:
                require(screen[0]==' '*26,screen)
        elif op.startswith('Wait '):
            record(op)
            if playing:
                check_road(screen, mode, v, offset)
            waits.append(float(op[5:]))
        elif op=='ClrHome':
            record(op)
            results = bool(rescue)
            screen=[' '*26]*bottom
        elif op.rstrip()=='Pause':
            record('pause')
            if results:
                require(v['K']==mode and len(messages)==1 and rescue, (v, messages, rescue))
                require(v['G']==1+(v['F']-10)//1000, v)
                check_result(screen,mode,v)
                require(waits[4:8] == [0.30,0.45,0.45,0.35], waits[:8])
                # All variables assigned by the program must be released on normal exit.
                cleanup=ops[pc:]
                require(cleanup[0]=='ClrHome',cleanup)
                require(all(x.startswith('DelVar ') for x in cleanup[1:]),cleanup)
                require(set(v)=={x[-1] for x in cleanup[1:]}, (v,cleanup))
                return v,messages[0],rescue,waits
            if not chosen:
                require(screen[-1]==' '*10+'TITAN'+' '*11, screen)
                require(screen[-2]==' '*5+'COPYRIGHT(C)2026'+' '*5, screen)
                require(waits==[0.50,0.45,0.47,0.47], waits)
        elif op.startswith('DelVar '):
            v.pop(op[-1],None)
        elif '→' in op:
            expr,var=op.split('→')
            if expr=='getKey':
                ref={1:'J',2:'I',3:'E',4:'E'}[mode]
                left=v[ref]
                if rng is not None:
                    # Drive inside the upcoming row for a while, then steer into a wall.
                    following = {1:'I',2:'E',3:'D',4:'D'}[mode]
                    dest = v[following]+rng.randrange(1,5)
                    key = 24 if dest<v['A'] else 26 if dest>v['A'] else 0
                    if not key:
                        key = rng.choice((0,0,0,21,25,105))
                    if v['F'] >= 1100+10*seed:
                        key = 24 if seed%2 else 26
                elif edge:
                    dest=left+(1 if edge<0 else 4)
                    if v['F']>=300:
                        dest+=edge
                    key=24 if dest<v['A'] else 26 if dest>v['A'] else 0
                elif v['F']>=final-20:
                    key=24
                else:
                    key=21 if v['F']==10 else 0
                record('key',key)
                v[var]=key
            elif expr.rstrip(')')=='randInt(⁻1,1':
                v[var]=rng.randint(-1,1) if rng else edge
                record('turn',v[var])
            else:
                v[var]=number(expr,v)
        else:
            require(op in ('Full','Classic','Then') or op.startswith('Lbl '),op)
    raise ValueError('Run did not terminate')


def expected(mode,score):
    if mode==4 and score<=1000:
        return 'BACK AFTER 28 YEARS!'
    if score<500:
        return 'WELCOME TO 1998!' if mode==3 else 'CRASH AND BURN!'
    if mode==1:
        return 'TRY 100CC NEXT!'
    if mode>=3 and score>5000:
        return 'NICE PRIORITIES!'
    if score>2000:
        return 'KART ATTACK!'
    if score>1000:
        return 'ON A ROLL!'
    return 'WHEEL DONE!'


def traces(source):
    # Hash the ordered draws, clears, waits, pauses, inputs and turns.
    code = tokenize(source)
    for mode in range(1,5):
        digest = sha256()
        for seed in range(32):
            run(code,mode,seed=seed,trace=digest)
        yield digest.hexdigest()


# 32 routes per class, captured with the same model from the hardware-tested T08.
# T08 file SHA-256: 3320dd58d8f7ceb1557958512efbe34bbb6b895290b7d5580333167435bddc09
T08_TRACES = (
    'e1476c27034bd5ff1fafec488cb165155b5554dfff5eccf296ae2a62fa5ed205',
    'e949a632fc8068fe441eeb9dc4fb394f090b4c5d8a858735b8d70a7c06061a6e',
    '870a3fde49a273f57482a26f508632c9d43f9411da3d258119903915c5b0786b',
    '6d4582f81fd32d830593e09cf3df7199f4e98486bd8a84889e27a0b2793a0b73',
)


def main():
    verify_files()
    game=(ce.ROOT/'src/GOKARTCE.tibasic').read_text(encoding='utf-8')
    alt=(ce.ROOT/'compat/GOKARTCE.tibasic').read_text(encoding='utf-8')
    require(alt==compat.backup(game), 'compatibility backup')
    require(tuple(traces(game)) == T08_TRACES, 'T08 event order changed')
    print('128 varied races match T08 timing requests, inputs and display operations')
    for bottom,source in [(9,game),(8,alt)]:
        code=tokenize(source)
        # All four classes must use the same countdown and small explosion.
        require(source.count('Output('+str(bottom-6)+',7,"+-+")') == 1, 'signal')
        require(source.count('"***"') == 3, '3 by 3 blasts')
        for retain in (True,False):
            for mode in range(1,5):
                for score in [20,50,110,160,190,490,500,990,1000,1010,1070,2000,2010,5000,5010]:
                    v,msg,rescue,waits=run(code,mode,final=score,bottom=bottom,retain=retain)
                    require(v['F']==score and msg==expected(mode,score), (mode,v,msg))
                    require(waits.count([0.18,0.12,0.08,0.04][mode-1])==score//10,waits)
                    steps = 9 if mode==4 else 4
                    sequence = [0.28,0.60,0.30,0.06]+[0.26]*(steps-1)+[1.35]
                    require(waits[-len(sequence):]==sequence,waits[-len(sequence):])
                for edge in [-1,1]:
                    v,msg,rescue,waits=run(code,mode,edge=edge,bottom=bottom,retain=retain)
                    target=(3 if edge<0 else 24) if mode==4 else (7 if edge<0 else 20)
                    require(v['A']==target,(mode,v,edge))
                    origin = 1 if mode==4 else 6
                    require(rescue==list(range(origin,max(origin+1,target-1))),rescue)
            print('Bottom row',bottom,'retain',retain,'passed 60 scores and 8 edge runs')


if __name__=='__main__':
    main()
