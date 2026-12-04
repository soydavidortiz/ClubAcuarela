import re
from collections import Counter
p=r'C:\Users\webmaster.comunicaci\.local\share\opencode\tool-output\tool_1f90c35fe001s0dOJMomfPi416'
s=open(p,encoding='utf-8',errors='ignore').read()
for m in re.findall(r'<link[^>]+href=["\']([^"\']+\.css[^"\']*)["\']', s, re.I)[:30]:
    print('CSS',m)
hexes=re.findall(r'#[0-9a-fA-F]{3,8}\b', s)
for c,n in Counter(hexes).most_common(60):
    print('HEX',c,n)
for m in re.findall(r'rgba?\([^\)]+\)', s)[:60]:
    print('RGB',m)
