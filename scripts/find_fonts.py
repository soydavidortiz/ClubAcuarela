import re
p=r'C:\Users\webmaster.comunicaci\.local\share\opencode\tool-output\tool_1f90c35fe001s0dOJMomfPi416'
s=open(p,encoding='utf-8',errors='ignore').read()
# find google fonts and font-family
seen=set()
for m in re.findall(r'fonts\.googleapis\.com[^"\'\s>]+', s):
    if m not in seen:
        print('GFONT',m)
        seen.add(m)
for m in re.findall(r'family=[^"\'&>\s]+', s):
    if m not in seen:
        print('FAM',m)
        seen.add(m)
for m in re.findall(r'font-family\s*:[^;}{]+', s, re.I)[:40]:
    m=m.strip()
    if m not in seen:
        print('FF',m)
        seen.add(m)
