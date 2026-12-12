import json
import sys
from pathlib import Path
import textengine as t


def main():
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    doc = t.Text(
        t.Heading('Supplied study', id='heading'),
        t.Paragraph('Initial note', id='note'),
        t.Paragraph('Keep this exact.', id='keep'),
        t.Metric(label='Signal', value='9007199254740993.0000000000000001', unit='mV', uncertainty='owner supplied +/-0.2', source='Lab A r7', id='signal'),
        t.Metric(label='Zero', value='-0', id='zero'),
        t.Equation(latex='x^2', id='math'),
        t.Code(text="raise RuntimeError('not executed')", language='python', id='code'),
        id='trial', title='Laboratory note',
    )
    inspection = t.Inspect(doc)
    note = next(node for node in inspection['nodes'] if node['id'] == 'note')
    assert note['type'] == 'paragraph'
    doc = t.Update(doc, target=note['id'], content=t.Paragraph('Verified explanation'))
    doc = t.Update(doc, target='note', action='after', content=t.Paragraph('Temporary paragraph', id='temporary'))
    doc = t.Update(doc, target='temporary', action='remove')
    doc = t.Update(doc, target='keep', action='move', before='note')
    failures = []
    for label, attempt in [
        ('unsupported_action', lambda: t.Update(doc, target='note', content=t.Paragraph('Unsupported estimate request'), action='estimate')),
        ('invalid_component_style', lambda: t.Update(doc, StyleParams=t.StyleParams(color='red'))),
    ]:
        try:
            attempt()
        except Exception as error:
            failures.append({'request': label, 'exception': type(error).__name__, 'message': str(error), 'refused': True})
        else:
            raise RuntimeError('Invalid request unexpectedly succeeded: ' + label)
    (out / 'refusals.json').write_text(json.dumps(failures, indent=2), encoding='utf-8')
    doc = t.Update(doc, ThemeParams=t.ThemeParams(mode='ink'), TypographyParams=t.TypographyParams(font_size=21, line_height=1.6))
    doc = t.Update(doc, target='note', content=t.Paragraph([t.Span('Verified explanation', bold=True)], StyleParams=t.StyleParams(color='#146C94', font_weight=700)))
    doc = t.Update(doc, target='signal', content=t.Metric(label='Signal', value='9007199254740993.0000000000000002', unit='mV', uncertainty='owner supplied +/-0.2', source='Lab A r7'))
    t.Save(doc, out / 'component.json')
    reopened = t.Open(out / 'component.json')
    t.Export(reopened, out / 'component.html')
    companion = t.Text(t.Paragraph('Other component', id='note'), id='companion')
    embed = '<!doctype html><html><head><meta charset="utf-8"><title>Laboratory note</title>' + str(t.Assets()) + '</head><body>' + str(t.Render(reopened, assets=False)) + str(t.Render(companion, assets=False)) + '</body></html>'
    (out / 'embed.html').write_text(embed, encoding='utf-8')


if __name__ == '__main__':
    main()
