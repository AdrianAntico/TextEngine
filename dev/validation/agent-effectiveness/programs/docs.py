"""Public-API TextEngine authoring trial; output directory must be new."""
import json
from pathlib import Path
import sys
from textengine import (
    Text, Heading, Paragraph, Metric, Equation, Code, Span,
    StyleParams, ThemeParams, TypographyParams, Inspect, Update,
    Save, Open, Export, Assets, Render,
)


def main():
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=True)
    component = Text(
        Heading('Supplied study', id='heading'),
        Paragraph('Initial note', id='note'),
        Paragraph('Keep this exact.', id='keep'),
        Metric(label='Signal', value='9007199254740993.0000000000000001',
               unit='mV', uncertainty='owner supplied +/-0.2', source='Lab A r7', id='signal'),
        Metric(label='Zero', value='-0', id='zero'),
        Equation(latex='x^2', id='math'),
        Code(text="raise RuntimeError('not executed')", language='python', id='code'),
        id='trial', title='Laboratory note',
    )
    refusals = []
    try:
        Update(component, target='note', action='estimate')
    except Exception as exc:
        refusals.append({'request': 'action=estimate', 'exception': type(exc).__name__, 'message': str(exc)})
    else:
        raise AssertionError('Unsupported action was accepted')

    inspected = Inspect(component)
    note = next(node for node in inspected['nodes'] if node['id'] == 'note')
    assert note['type'] == 'paragraph'
    component = Update(component, target='note', content=Paragraph('Verified explanation'))
    component = Update(component, target='note', action='after', content=Paragraph('Temporary note', id='temporary'))
    component = Update(component, target='temporary', action='remove')
    component = Update(component, target='keep', action='move', before='note')

    try:
        Update(component, StyleParams=StyleParams(color='red'))
    except Exception as exc:
        refusals.append({'request': 'component StyleParams(color=red)', 'exception': type(exc).__name__, 'message': str(exc)})
    else:
        raise AssertionError('Invalid color was accepted')
    component = Update(component, StyleParams=StyleParams(),
                       ThemeParams=ThemeParams(mode='ink'),
                       TypographyParams=TypographyParams(font_size=21, line_height=1.6))
    component = Update(component, target='note', content=Paragraph(
        [Span('Verified explanation', bold=True)],
        StyleParams=StyleParams(color='#146C94', font_weight=700)))
    component = Update(component, target='signal', content=Metric(
        label='Signal', value='9007199254740993.0000000000000002', unit='mV',
        uncertainty='owner supplied +/-0.2', source='Lab A r7'))

    Save(component, str(output / 'component.json'))
    reopened = Open(str(output / 'component.json'))
    assert Inspect(reopened) == Inspect(component)
    Export(reopened, str(output / 'component.html'))
    companion = Text(Paragraph('Other component', id='note'), id='companion')
    embed = ('<!doctype html><html><head><meta charset="utf-8">'
             '<title>Laboratory components</title>' + str(Assets()) +
             '</head><body>' + str(Render(reopened, assets=False)) +
             str(Render(companion, assets=False)) + '</body></html>')
    (output / 'embed.html').write_text(embed, encoding='utf-8')
    (output / 'refusals.json').write_text(json.dumps(refusals, indent=2), encoding='utf-8')


if __name__ == '__main__':
    main()
