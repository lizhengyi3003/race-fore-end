"""Dependency-free structural checks; no application imports or network access."""
import ast
import json
import pathlib
import subprocess
import sys

root = pathlib.Path.cwd()
paths = subprocess.check_output(['git', 'ls-files', '-z']).decode().split('\0')
paths = [p for p in paths if p]
errors = []
readme = root / 'README.md'
if not readme.exists() or len(readme.read_text(encoding='utf-8-sig').strip()) < 120:
    errors.append('README.md must explain the project and its entry points')
for path in paths:
    file = root / path
    if not file.is_file():
        continue
    if path.endswith('.py'):
        try:
            ast.parse(file.read_text(encoding='utf-8-sig'), filename=path)
        except (SyntaxError, UnicodeError) as exc:
            errors.append(f'{path}: {exc}')
    if path.endswith('.json') and not any(part in path.split('/') for part in ['node_modules', '.vscode', 'vendor']):
        try:
            json.loads(file.read_text(encoding='utf-8-sig'))
        except (ValueError, UnicodeError) as exc:
            errors.append(f'{path}: {exc}')
for error in errors:
    print(error, file=sys.stderr)
print(f'Checked {len(paths)} tracked paths; {len(errors)} errors. No runtime, device or deployment operations.')
sys.exit(bool(errors))
