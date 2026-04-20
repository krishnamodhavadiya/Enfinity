import sys

with open('index.html', 'rb') as f:
    raw = f.read()

# The file is saved with UTF-8 BOM or just UTF-8, but the special chars were 
# double-encoded: originally UTF-8 bytes, treated as Latin-1, then saved again as UTF-8.
# So "—" (U+2014) became bytes E2 80 94 in UTF-8,
# those bytes were misread as Latin-1 chars â€", 
# then those chars were saved as UTF-8: C3A2 C2802 E2809C -> no that's wrong
# 
# Let's just do direct byte-level substitution of the known bad sequences:

replacements = [
    (b'\xe2\x80\x94', '—'.encode('utf-8')),   # em dash
    (b'\xe2\x84\xa2', '™'.encode('utf-8')),   # trademark
    (b'\xe2\x88\x9e', '∞'.encode('utf-8')),   # infinity
    (b'\xe2\x86\x92', '→'.encode('utf-8')),   # right arrow
    (b'\xc2\xb7', '·'.encode('utf-8')),       # middle dot
    (b'\xe2\x98\xbe', '☾'.encode('utf-8')),   # crescent moon
    (b'\xc2\xa9', '©'.encode('utf-8')),       # copyright
    (b'\xe2\x95\x90', '═'.encode('utf-8')),   # box drawing
]

# First decode as utf-8 to get unicode string
try:
    text = raw.decode('utf-8')
    print("Decoded as UTF-8 ok")
    print("Sample: title=", text[text.find('<title>')+7:text.find('</title>')])
except Exception as e:
    print(f"UTF-8 failed: {e}")
    sys.exit(1)

# Now do string replacements - the mojibake sequences as unicode strings
str_replacements = [
    ('\u00e2\u0080\u0094', '\u2014'),  # â€" -> —
    ('\u00e2\u0084\u00a2', '\u2122'),  # â„¢ -> ™
    ('\u00e2\u0088\u009e', '\u221e'),  # âˆž -> ∞
    ('\u00e2\u0086\u0092', '\u2192'),  # â†' -> →
    ('\u00c2\u00b7', '\u00b7'),        # Â· -> ·
    ('\u00e2\u0098\u00be', '\u263e'),  # â˜¾ -> ☾
    ('\u00c2\u00a9', '\u00a9'),        # Â© -> ©
]

count = 0
for bad, good in str_replacements:
    n = text.count(bad)
    count += n
    text = text.replace(bad, good)
    if n > 0:
        print(f"  Replaced {n}x: {repr(bad)} -> {repr(good)}")

# Also fix box drawing characters in comments
text = text.replace('\u00e2\u0095\u0090', '\u2550')  # â• -> ═

# Fix typo
text = text.replace('Appael\u2122', 'Apparel\u2122')

print(f"\nTotal replacements: {count}")

with open('index.html', 'w', encoding='utf-8', newline='') as f:
    f.write(text)

print("Done!")
