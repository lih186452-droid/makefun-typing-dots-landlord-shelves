from pathlib import Path

line = "My landlord typed for 110 seconds and stopped right as I hung two unauthorized shelves at 6:30 PM. Put the drill down slowly."
source = (Path(__file__).parent / 'main.py').read_text(encoding='utf-8')
assert line in source
assert len(line) <= 140
print('OK')
