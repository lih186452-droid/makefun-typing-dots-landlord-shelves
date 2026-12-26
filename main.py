from pathlib import Path

line = "My landlord typed for 110 seconds and stopped right as I hung two unauthorized shelves at 6:30 PM. Put the drill down slowly."
limit = 140
assert len(line) <= limit
output = Path('/output')
output.mkdir(parents=True, exist_ok=True)
(output / 'entry.txt').write_text(line + '\n', encoding='utf-8')
