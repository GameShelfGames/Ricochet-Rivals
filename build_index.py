import json, pathlib
for folder in ('levels', 'powerups', 'skins', 'guns', 'screens', 'battlepass'):
    d = pathlib.Path(folder)
    names = []
    for f in sorted(d.glob('*.json')):
        if f.name == 'index.json':
            continue
        try:
            json.loads(f.read_text(encoding='utf-8-sig'))
            names.append(f.name)
        except ValueError as e:
            print(f'::warning file={f.as_posix()}::Skipped, broken JSON: {e}')
    (d / 'index.json').write_text(json.dumps(names, indent=1))
    print(folder, len(names))
