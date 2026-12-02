import re,glob,os,sys
R='/tmp/claude-0/-home-user-NSELIB/c9bec216-bd0e-5b3c-96ca-282aa41b5511/scratchpad/n500raw'
P='/home/user/NSELIB/research_notes/n500_profiles'
def ratios(sym):
    f=f'{R}/{sym}/screener.txt'
    if not os.path.exists(f): return None
    t=open(f,errors='ignore').read().replace('\n',' ')
    j=t.find('ROCE %')
    if j<0: return None
    i=t.rfind('Ratios',0,j)
    seg=t[i:j+400]
    yrs=re.findall(r'(Mar|Jun|Sep|Dec) (\d{4})',seg[:1500])
    m=re.search(r'ROCE %((?:\s*\|\s*-?[\d.]*%?)+)',seg)
    if not m: return None
    vals=[v.strip() for v in m.group(1).split('|') if v.strip()]
    return yrs,vals
bad=[]
for p in glob.glob(f'{P}/*/*.md'):
    s=os.path.basename(p)[:-3]
    if s.startswith('_'): continue
    r=ratios(s)
    if not r: continue
    yrs,vals=r
    if len(vals)<2: continue
    last=vals[-1].rstrip('%'); prev=vals[-2].rstrip('%')
    if last==prev: continue
    txt=open(p).read()
    for m in re.finditer(r'[^.\n]*ROCE[^.\n]*',txt):
        line=m.group(0)
        if 'FY26' not in line and 'latest' not in line.lower(): continue
        nums=re.findall(r'(-?\d+(?:\.\d+)?)\s*%',line)
        if prev in nums and last not in nums:
            bad.append((s,last,prev,line.strip()[:160]))
print(len(bad))
for b in bad: print(b)
