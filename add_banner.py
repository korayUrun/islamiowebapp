import os
import re

html_files = [
    "/Users/koray/Desktop/islamiowebapp/index.html",
    "/Users/koray/Desktop/islamiowebapp/privacy.html",
    "/Users/koray/Desktop/islamiowebapp/support.html",
    "/Users/koray/Desktop/islamiowebapp/terms.html"
]

replacement = """  <div class="site-shell">
    <div class="announcement-bar">
      <span data-i18n="store_availability">Live on App Store, coming soon to Play Store!</span>
    </div>
    <header class="topbar">"""

for file_path in html_files:
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    if '<div class="announcement-bar">' not in content:
        content = content.replace('  <div class="site-shell">\n    <header class="topbar">', replacement)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)

print("HTML files updated with announcement bar.")
