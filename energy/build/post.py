"""Post-process raw.pptx (unzipped in ./u): shape-level links, unique ids, animations, transitions."""
import re, glob, os

def effect(ids, kind, spid, delay_node, extra=None):
    """one effect <p:par>; kind: fade | wipe | spin"""
    n = lambda: next(ids)
    if kind == 'spin':
        dur = extra or 1000
        return (f'<p:par><p:cTn id="{n()}" presetID="8" presetClass="emph" presetSubtype="0" repeatCount="indefinite" fill="hold" nodeType="{delay_node}">'
                f'<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
                f'<p:animRot by="21600000"><p:cBhvr><p:cTn id="{n()}" dur="{dur}" fill="hold"/><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>'
                f'<p:attrNameLst><p:attrName>r</p:attrName></p:attrNameLst></p:cBhvr></p:animRot></p:childTnLst></p:cTn></p:par>')
    pid, sub, flt = ('22', '8', 'wipe(right)') if kind == 'wipe' else ('10', '0', 'fade')
    return (f'<p:par><p:cTn id="{n()}" presetID="{pid}" presetClass="entr" presetSubtype="{sub}" fill="hold" grpId="0" nodeType="{delay_node}">'
            f'<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
            f'<p:set><p:cBhvr><p:cTn id="{n()}" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn>'
            f'<p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl><p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst></p:cBhvr>'
            f'<p:to><p:strVal val="visible"/></p:to></p:set>'
            f'<p:animEffect transition="in" filter="{flt}"><p:cBhvr><p:cTn id="{n()}" dur="500"/><p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl></p:cBhvr></p:animEffect>'
            f'</p:childTnLst></p:cTn></p:par>')

def group(ids, effects):
    """wrap a list of (kind, spid, extra) as one click: first clickEffect, rest withEffect"""
    inner = ''.join(effect(ids, k, sp, 'clickEffect' if i == 0 else 'withEffect', ex) for i, (k, sp, ex) in enumerate(effects))
    return (f'<p:par><p:cTn id="{next(ids)}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>'
            f'<p:par><p:cTn id="{next(ids)}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{inner}'
            f'</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')

stats = {'links': 0, 'trig': 0, 'seq': 0, 'spin': 0}
for f in sorted(glob.glob('u/ppt/slides/slide*.xml'), key=lambda p: int(re.findall(r'\d+', os.path.basename(p))[0])):
    x = open(f, encoding='utf8').read()
    # 1. shape-level hyperlinks
    def fix_sp(m):
        sp = m.group(0)
        h = re.search(r'<a:hlinkClick r:id="([^"]+)" action="([^"]+)"', sp)
        if not h:
            return sp
        stats['links'] += 1
        sp = re.sub(r'<a:hlinkClick\b[^>]*?/>', '', sp)
        sp = re.sub(r'<a:hlinkClick\b.*?</a:hlinkClick>', '', sp, flags=re.S)
        sp = sp.replace(' u="sng"', '')
        sp = re.sub(r'(<p:cNvPr [^>]*?)(/?)>(\s*</p:cNvPr>)?', lambda c: c.group(1) + f'><a:hlinkClick r:id="{h.group(1)}" action="{h.group(2)}"/></p:cNvPr>', sp, count=1)
        return sp
    x = re.sub(r'<p:sp>.*?</p:sp>', fix_sp, x, flags=re.S)
    # 2. unique ids
    cnt = iter(range(1, 100000))
    x = re.sub(r'<p:cNvPr id="\d+"', lambda m: f'<p:cNvPr id="{next(cnt)}"', x)
    # 3. animations
    shapes = re.findall(r'<p:cNvPr id="(\d+)" name="([^"]*)"', x)
    trig, tg, seq, isText = {}, {}, {}, set()
    for sp in re.findall(r'<p:sp>.*?</p:sp>', x, flags=re.S):
        m = re.search(r'<p:cNvPr id="(\d+)"', sp)
        if m and '<a:t>' in sp:
            isText.add(m.group(1))
    for sid, name in shapes:
        p = name.split(':')
        if p[0] == 'trg':
            trig[p[1]] = sid
        elif p[0] in ('tgt', 'wipe', 'spin'):
            kind = {'tgt': 'fade', 'wipe': 'wipe', 'spin': 'spin'}[p[0]]
            tg.setdefault(p[1], []).append((kind, sid, int(p[2]) if kind == 'spin' and len(p) > 2 else None))
        elif p[0] == 'seq':
            seq.setdefault(int(p[1]), []).append(('fade', sid, None))
    if trig or seq:
        ids = iter(range(2, 100000))
        parts = []
        if seq:
            clicks = ''
            for k in sorted(seq):
                inner = ''.join(effect(ids, kd, sp, 'clickEffect' if i == 0 else 'withEffect', ex) for i, (kd, sp, ex) in enumerate(seq[k]))
                a, b = next(ids), next(ids)
                clicks += (f'<p:par><p:cTn id="{a}" fill="hold"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst><p:childTnLst>'
                           f'<p:par><p:cTn id="{b}" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>{inner}'
                           f'</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>')
            parts.append(f'<p:seq concurrent="1" nextAc="seek"><p:cTn id="{next(ids)}" dur="indefinite" nodeType="mainSeq"><p:childTnLst>{clicks}</p:childTnLst></p:cTn>'
                         '<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>'
                         '<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>')
            stats['seq'] += len(seq)
        for key, sid in trig.items():
            if key not in tg:
                continue
            stats['trig'] += 1
            stats['spin'] += sum(1 for e in tg[key] if e[0] == 'spin')
            body = group(ids, tg[key])
            parts.append(f'<p:seq concurrent="1" nextAc="seek"><p:cTn id="{next(ids)}" restart="whenNotActive" fill="hold" evtFilter="cancelBubble" nodeType="interactiveSeq">'
                         f'<p:stCondLst><p:cond evt="onClick" delay="0"><p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl></p:cond></p:stCondLst>'
                         f'<p:endSync evt="end" delay="0"><p:rtn val="all"/></p:endSync><p:childTnLst>{body}</p:childTnLst></p:cTn>'
                         f'<p:nextCondLst><p:cond evt="onClick" delay="0"><p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl></p:cond></p:nextCondLst></p:seq>')
        # ids must be in document order: renumber cTn ids sequentially
        timing = (f'<p:timing><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>{"".join(parts)}'
                  '</p:childTnLst></p:cTn></p:par></p:tnLst>')
        c2 = iter(range(1, 100000))
        timing = re.sub(r'<p:cTn id="\d+"', lambda m: f'<p:cTn id="{next(c2)}"', timing)
        ent = sorted({sp for k in seq for (_, sp, _) in seq[k]} | {sp for k in trig if k in tg for (kd, sp, _) in tg[k] if kd != 'spin'}, key=int)
        bld = ''.join(f'<p:bldP spid="{sp}" grpId="0" animBg="1"/>' for sp in ent if sp in isText)
        timing += (f'<p:bldLst>{bld}</p:bldLst>' if bld else '') + '</p:timing>'
        # entrance effects on non-text shapes must not carry grpId-less bldP; remove grpId for them
        for sp in ent:
            if sp not in isText:
                timing = re.sub(rf'(<p:cTn id="\d+" presetID="\d+" presetClass="entr" presetSubtype="\d+" fill="hold") grpId="0"( nodeType="\w+"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:set><p:cBhvr><p:cTn id="\d+" dur="1" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="{sp}"/>)', r'\1\2', timing)
    else:
        timing = ''
    trans = '<p:transition spd="med"><p:fade/></p:transition>'
    x = x.replace('</p:clrMapOvr>', '</p:clrMapOvr>' + trans + timing, 1)
    open(f, 'w', encoding='utf8').write(x)
print(stats)
