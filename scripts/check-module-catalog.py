import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1] / 'modules'
catalog = json.loads((root.parent/'module-catalog.json').read_text(encoding='utf-8'))
assert catalog['schemaVersion'] == 1 and catalog['defaultLocale'] == 'en'
locales = catalog['supportedLocales']
assert len(locales) == len(set(locales)) and set(locales) == {'en','tr','de','ar','ku','es','zh-CN','ja','fr','ru'}
rows = catalog['modules']
assert len(rows) == len({r['id'] for r in rows})
valid = lambda value: isinstance(value,str) and bool(value.strip()) and len(value) <= 100
for r in rows:
    assert {'id','name','label','category'} <= set(r)
    assert re.fullmatch(r'next[a-z0-9-]+',r['id'])
    assert valid(r['label'])
ids = {r['id'] for r in rows}
for locale in locales:
    if locale == 'en': continue
    translation = json.loads((root/'i18n'/f'{locale}.json').read_text(encoding='utf-8'))
    assert translation['schemaVersion'] == 1 and translation['locale'] == locale
    assert set(translation['labels']) == ids
    assert all(valid(v) for v in translation['labels'].values())
print(f'{len(rows)} module identities and {len(locales)} complete language editions verified.')
