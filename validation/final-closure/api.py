"""Independent TextEngine API-only consumer; argv1 must be an empty directory."""
from pathlib import Path
import json
import sys
import traceback
import textengine as te


def find_node(node, identity):
    if isinstance(node, dict):
        if node.get('attrs', {}).get('id') == identity:
            return node
        for child in node.get('content', []):
            found = find_node(child, identity)
            if found is not None:
                return found
    return None


def inspected_node(document, identity):
    result = find_node(te.Inspect(document)['document']['content'], identity)
    if result is None:
        raise LookupError(identity)
    return result


def main():
    output = Path(sys.argv[1]).resolve()
    if not output.is_dir() or any(output.iterdir()):
        raise ValueError('argv1 must be an existing empty output directory')
    doc = te.Text(
        te.Heading('Study', id='heading'),
        te.Disclosure('Section', [
            te.Paragraph('Original explanation', id='narrative'),
            te.Quote([te.Paragraph('Unrelated quote', id='quote-note')], id='quote'),
            te.Metric('Signal', '9007199254740993.0000000000000001', unit='mV',
                      uncertainty='supplied +/-0.2', source='owner r7', id='exact'),
            te.Equation('x^2', id='formula'),
        ], id='section'),
        te.Paragraph([te.Span('Source'), te.Citation(target='reference', label='[1]')], id='source-note'),
        te.Reference('[1]', 'Supplied owner record', 'https://example.org/source', id='reference'),
        te.Code("raise RuntimeError('not executed')", language='python', id='code'),
        id='study',
    )
    te.Save(doc, output / 'initial.json')
    original = te.Inspect(doc)
    narrative = inspected_node(doc, 'narrative')
    section = inspected_node(doc, 'section')
    assert narrative in section['content']
    print('Initial narrative:', json.dumps(narrative, ensure_ascii=False))
    doc = te.Update(doc, target='narrative', content=te.Paragraph(
        [te.Span('Revised explanation', bold=True)], id='narrative',
        StyleParams=te.StyleParams(color='#146C94')))
    doc = te.Update(doc, target='narrative', action='after',
                    content=te.Paragraph('Temporary', id='temporary'))
    doc = te.Update(doc, target='temporary', action='move', before='narrative')
    doc = te.Update(doc, target='temporary', action='remove')
    attrs = inspected_node(doc, 'exact')['attrs']
    doc = te.Update(doc, target='exact', content=te.Metric(
        attrs['label'], '9007199254740993.0000000000000002',
        unit=attrs['unit'], uncertainty=attrs['uncertainty'], source=attrs['source'],
        id='exact', StyleParams=te.StyleParams(**attrs['style'])))
    doc = te.Update(doc, target='exact', action='after',
                    content=te.Metric('Zero', '-0', id='zero'))
    doc = te.Update(doc, ThemeParams=te.ThemeParams(mode='ink'),
                    TypographyParams=te.TypographyParams(font_size=21))
    te.Save(doc, output / 'final.json')
    reopened = te.Open(output / 'final.json')
    te.Export(reopened, output / 'final.html')
    results = {identity: inspected_node(reopened, identity)
               for identity in ('exact', 'zero', 'narrative')}
    (output / 'inspection.json').write_text(json.dumps(results, indent=2), encoding='utf-8')
    print('Final results:', json.dumps(results, indent=2))
    before_refusal = te.Inspect(reopened)
    try:
        te.Update(reopened, target='reference', action='remove')
    except Exception as error:
        refusal = {'type': type(error).__name__, 'message': str(error)}
        (output / 'reference-removal-refusal.json').write_text(json.dumps(refusal, indent=2), encoding='utf-8')
        print('Reference removal refused:', json.dumps(refusal))
    else:
        raise AssertionError('Reference removal unexpectedly succeeded while citation remains')
    assert te.Inspect(reopened) == before_refusal
    # Compare only public Inspect snapshots; no native document mutation.
    for identity in ('heading', 'quote', 'quote-note', 'formula', 'source-note', 'reference', 'code'):
        assert inspected_node(reopened, identity) == find_node(original['document']['content'], identity)
    assert inspected_node(reopened, 'exact')['attrs']['value'] == '9007199254740993.0000000000000002'
    assert inspected_node(reopened, 'zero')['attrs']['value'] == '-0'
    print('Final artifact retained unchanged after the refused reference removal.')


if __name__ == '__main__':
    main()
