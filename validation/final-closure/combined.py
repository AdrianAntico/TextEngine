"""Independent Skill + MCP consumer. Content operations use real MCP tools only."""
import asyncio
import json
from pathlib import Path
import sys
from protocol import Protocol

def c(name, **arguments):
    return {'constructor': name, 'arguments': arguments}

async def main(output):
    folder = Path(output).resolve()
    if not folder.is_dir() or any(folder.iterdir()):
        raise ValueError('argv1 must be an existing empty output directory')
    async with Protocol(folder) as p:
        await p.call('discover_capabilities', task='construct edit scientific typography persistence')
        parameters = {}
        for operation in ['Text','Heading','Disclosure','Paragraph','Quote','Metric','Equation','Citation','Reference','Code','Span','StyleParams','ThemeParams','TypographyParams']:
            parameters[operation] = await p.call('get_parameters', operation=operation)
        spec = c('Text', id='study', content=[
            c('Heading', id='heading', content='Study'),
            c('Disclosure', id='section', summary='Section', content=[
                c('Paragraph', id='narrative', content='Original explanation'),
                c('Quote', id='quote', content=[c('Paragraph', id='quote-note', content='Unrelated quote')]),
                c('Metric', id='exact', label='Signal', value='9007199254740993.0000000000000001', unit='mV', uncertainty='supplied +/-0.2', source='owner r7'),
                c('Equation', id='formula', latex='x^2')]),
            c('Paragraph', id='source-note', content=[c('Span', text='Source'), c('Citation', target='reference', label='[1]')]),
            c('Reference', id='reference', label='[1]', content='Supplied owner record', href='https://example.org/source'),
            c('Code', id='code', text="raise RuntimeError('not executed')", language='python')])
        await p.call('create_component', filename='initial.json', spec=spec)
        # Explicit full native readback is relayed unchanged to the actual MCP
        # save operation. No native document mutation or reconstruction occurs.
        readback = await p.call('inspect_component', filename='initial.json', include_document=True)
        state = await p.call('save_component', filename='final.json', document=readback['document'])
        section = await p.call('inspect_component', filename='final.json', target='section')
        found = await p.call('inspect_component', filename='final.json', query='Original explanation')
        narrative = await p.call('inspect_component', filename='final.json', target='narrative')
        print('INITIAL_INSPECTION', json.dumps({'section':section,'found':found,'narrative':narrative}))
        async def edit(**arguments):
            nonlocal state
            state = await p.call('update_component', filename='final.json', expected_digest=state['state_digest'], **arguments)
            return state
        await edit(target='narrative', content=c('Paragraph', content=[c('Span', text='Revised explanation', bold=True)], StyleParams=c('StyleParams', color='#146C94')))
        await edit(target='narrative', action='after', content=c('Paragraph', id='temporary', content='Temporary'))
        await edit(target='temporary', action='move', before='narrative')
        await edit(target='temporary', action='remove')
        exact = await p.call('inspect_component', filename='final.json', target='exact')
        attrs = exact['matches'][0]['attrs']
        # Reuse all supplied scientific metadata read back through MCP.
        await edit(target='exact', content=c('Metric', label=attrs['label'], value='9007199254740993.0000000000000002', unit=attrs['unit'], uncertainty=attrs['uncertainty'], source=attrs['source'], StyleParams=c('StyleParams', **attrs['style'])))
        await edit(target='exact', action='after', content=c('Metric', id='zero', label='Zero', value='-0'))
        typography = {item['name']:item['default'] for item in parameters['TypographyParams']['parameters']}
        typography['font_size'] = 21
        theme = {item['name']:item['default'] for item in parameters['ThemeParams']['parameters']}
        theme['mode'] = 'ink'
        await edit(configuration=[c('ThemeParams', **theme), c('TypographyParams', **typography)])
        # inspect_component reopens the persisted file before export.
        reopened = await p.call('inspect_component', filename='final.json')
        exported = await p.call('export_component', filename='final.json', output='final.html', expected_digest=reopened['state_digest'])
        results = {}
        for target in ['exact','zero','narrative']:
            results[target] = await p.call('inspect_component', filename='final.json', target=target)
        before_refusal = reopened['state_digest']
        try:
            await edit(target='reference', action='remove')
        except ValueError as error:
            refusal = str(error)
            (folder/'reference-refusal.txt').write_text(refusal, encoding='utf8')
            explanation = await p.call('explain_error', message=refusal)
        else:
            raise RuntimeError('Expected citation-integrity refusal was not returned')
        after_refusal = await p.call('inspect_component', filename='final.json')
        if after_refusal['state_digest'] != before_refusal:
            raise RuntimeError('Refused removal changed final state')
        print('FINAL_RESULTS', json.dumps({'nodes':results,'export':exported,'refusal':refusal,'explanation':explanation,'unchanged_digest':after_refusal['state_digest']}, indent=2))

if __name__ == '__main__':
    asyncio.run(main(sys.argv[1]))
