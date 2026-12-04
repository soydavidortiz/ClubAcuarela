import re, pathlib

p = pathlib.Path(r'c:\wamp64\www\acuarela\propuesta\styles.css')
s = p.read_text(encoding='utf-8')

# Core variables
replacements = [
    ('--brand:#0077ff;', '--brand:#004AAD;'),
    ('--brand-2:#00b4d8;', '--brand-2:#245fad;'),
    ('--brand-3:#00d4ff;', '--brand-3:#2ea3f2;'),
    ('--deep:#004aad;', '--deep:#002d6b;'),
    # rgba tuned to #004AAD (0,74,173) and related blues
    ('rgba(0,119,255,.28)', 'rgba(0,74,173,.28)'),
    ('rgba(0,119,255,.35)', 'rgba(0,74,173,.35)'),
    ('rgba(0,119,255,.22)', 'rgba(0,74,173,.22)'),
    ('rgba(0,119,255,.25)', 'rgba(0,74,173,.25)'),
    ('rgba(0,119,255,.18)', 'rgba(0,74,173,.18)'),
    ('rgba(0,119,255,.12)', 'rgba(0,74,173,.12)'),
    ('rgba(0,119,255,.1)', 'rgba(0,74,173,.10)'),
    ('rgba(0,119,255,.10)', 'rgba(0,74,173,.10)'),
    ('rgba(0,119,255,.08)', 'rgba(0,74,173,.08)'),
    ('rgba(0,74,173,.08)', 'rgba(0,74,173,.08)'),
    ('rgba(0,86,179, .12)', 'rgba(0,74,173,.12)'),
    ('rgba(0,86,179, .18)', 'rgba(0,74,173,.18)'),
    ('rgba(0,86,179,.12)', 'rgba(0,74,173,.12)'),
    ('rgba(0,86,179,.16)', 'rgba(0,74,173,.16)'),
    ('rgba(0,86,179,.18)', 'rgba(0,74,173,.18)'),
    ('rgba(0,86,179,.10)', 'rgba(0,74,173,.10)'),
    ('rgba(0,86,179,.1)', 'rgba(0,74,173,.10)'),
    ('rgba(0,180,216,.22)', 'rgba(36,95,173,.22)'),
    ('rgba(0,180,216,.18)', 'rgba(36,95,173,.18)'),
    ('rgba(0,180,216,.12)', 'rgba(36,95,173,.12)'),
    ('rgba(0,180,216,.45)', 'rgba(36,95,173,.45)'),
    ('rgba(0,180,216,.55)', 'rgba(36,95,173,.55)'),
    ('rgba(0,168,232,.18)', 'rgba(36,95,173,.20)'),
    # gradients tuned
    ('linear-gradient(135deg,var(--brand),var(--brand-3))', 'linear-gradient(135deg,var(--brand),var(--brand-2))'),
    ('#3dd6ff', '#2ea3f2'),
    ('#7ff3ff', '#9fd4ff'),
]
for a,b in replacements:
    s = s.replace(a,b)

p.write_text(s, encoding='utf-8')
print('updated')
