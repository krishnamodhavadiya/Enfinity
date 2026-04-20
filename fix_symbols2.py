import sys

f = open('index.html', 'r', encoding='utf-8')
text = f.read()
f.close()

bad_chars = {
    '\xe2\u20ac\u201d': '—', # em dash
    '\xe2\u201e\xa2': '™', # trademark
    '\xe2\u02c6\u017e': '∞', # infinity
    '\xe2\u2020\u2019': '→', # right arrow
    '\xc2\xb7': '·', # middle dot
    '\xe2\u02dc\xbe': '☾', # crescent moon
    '\xc2\xa9': '©', # copyright
    '\xe2\u2022': '═', # box drawing
    'Appael\u2122': 'Apparel\u2122',
    'Appael™': 'Apparel™'
}

count = 0
for bad, good in bad_chars.items():
    if bad in text:
        n = text.count(bad)
        text = text.replace(bad, good)
        count += n
        print(f'Replaced {n} of {ascii(bad)}')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(text)

print(f'Total replacements: {count}')
