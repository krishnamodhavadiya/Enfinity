$file = 'index.html'
$content = [System.IO.File]::ReadAllText($file, [System.Text.Encoding]::UTF8)

# Fix double-encoded UTF-8 characters (mojibake)
$content = $content.Replace([char]0x00E2 + [char]0x0080 + [char]0x0094, [char]0x2014)  # â€" -> —
$content = $content.Replace([char]0x00E2 + [char]0x0084 + [char]0x00A2, [char]0x2122)  # â„¢ -> ™
$content = $content.Replace([char]0x00E2 + [char]0x0088 + [char]0x009E, [char]0x221E)  # âˆž -> ∞
$content = $content.Replace([char]0x00E2 + [char]0x0086 + [char]0x0092, [char]0x2192)  # â†' -> →
$content = $content.Replace([char]0x00C2 + [char]0x00B7, [char]0x00B7)                 # Â· -> ·
$content = $content.Replace([char]0x00E2 + [char]0x0098 + [char]0x00BE, [char]0x263E)  # â˜¾ -> ☾
$content = $content.Replace([char]0x00C2 + [char]0x00A9, [char]0x00A9)                 # Â© -> ©
# Box drawing characters
$content = $content.Replace([char]0x00E2 + [char]0x0095 + [char]0x0090, [char]0x2550)  # â• -> ═

# Fix typo
$content = $content.Replace('Appael', 'Apparel')

[System.IO.File]::WriteAllText($file, $content, [System.Text.Encoding]::UTF8)
Write-Host "Done - symbols fixed"
