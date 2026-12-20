"""Check the optional Instagram house format. Requires Python 3."""
import re
import sys
from pathlib import Path

def check(text):
    text = text.strip()
    parts = re.split(r'\n[ \t]*\n+', text)
    errors = []
    if not 450 <= len(text) <= 499:
        errors.append('Aim for 450–499 characters.')
    if len(parts) not in (4, 5):
        errors.append('Use 3–4 paragraphs plus a separate hashtag block.')
    if text.count('#') != 3 or not re.fullmatch(r'#\w+(?:\s+#\w+){2}', parts[-1]):
        errors.append('End with exactly three hashtags.')
    if any(c in text for c in '!;—'):
        errors.append('Remove exclamation marks, semicolons and em dashes.')
    return len(text), errors

if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('Usage: python check_caption.py caption.txt')
    n, issues = check(Path(sys.argv[1]).read_text(encoding='utf-8-sig'))
    print(n, 'characters')
    print('\n'.join(issues) or 'Structure passed. Check voice, claims, keywords and emojis manually.')
    sys.exit(bool(issues))
