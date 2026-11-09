"""Frozen-task solution: all native document operations use the real MCP server."""
import asyncio
import json
import sys
from pathlib import Path
from protocol import Protocol


def ctor(name, **arguments):
    return {'constructor': name, 'arguments': arguments}


async def main(out):
    if not out.is_dir() or any(out.iterdir()):
        raise ValueError('argv[1] must be an already-created empty output directory')
    async with Protocol(out) as c:
        await c.client.list_tools()
        await c.call('discover_capabilities', task='construct edit format persistence embedding')
        for operation in ('Text', 'Paragraph', 'Metric', 'Span', 'StyleParams', 'TypographyParams', 'ThemeParams', 'Update'):
            await c.call('get_parameters', operation=operation)
        await c.call('get_example', example_id='embedding')
        await c.call('create_component', filename='component.json', spec=ctor('Text', id='trial', title='Laboratory note', content=[
            ctor('Heading', content='Supplied study', id='heading'),
            ctor('Paragraph', content='Initial note', id='note'),
            ctor('Paragraph', content='Keep this exact.', id='keep'),
            ctor('Metric', label='Signal', value='9007199254740993.0000000000000001', unit='mV', uncertainty='owner supplied +/-0.2', source='Lab A r7', id='signal'),
            ctor('Metric', label='Zero', value='-0', id='zero'),
            ctor('Equation', latex='x^2', id='math'),
            ctor('Code', text="raise RuntimeError('not executed')", language='python', id='code'),
        ]))
        async def inspect(**kw):
            return await c.call('inspect_component', filename='component.json', **kw)
        async def update(**kw):
            current = await inspect()
            return await c.call('update_component', filename='component.json', expected_digest=current['state_digest'], **kw)
        await inspect(query='Initial note')
        await inspect(target='note')
        await update(target='note', content=ctor('Paragraph', content='Verified explanation'))
        await update(target='note', action='after', content=ctor('Paragraph', content='Temporary paragraph', id='temporary'))
        await update(target='temporary', action='remove')
        await update(target='keep', action='move', before='note')
        # Execute each requested invalid operation and preserve the server refusal.
        refusals=[]
        for invalid in (
            {'target':'signal', 'action':'estimate'},
            {'configuration':[ctor('StyleParams', color='red')]},
        ):
            try:
                await update(**invalid)
            except ValueError as error:
                refusals.append(str(error))
                await c.call('explain_error', message=str(error))
            else:
                raise AssertionError('Required invalid request unexpectedly succeeded')
        await update(configuration=[ctor('ThemeParams', mode='ink', accent=None), ctor('TypographyParams', font_family='serif', font_size=21, line_height=1.6, max_width=860, font_weight=400, letter_spacing=0, align='left', direction='auto', min_font_size=16, fluid=False, FontAxisParams=[])])
        await update(target='note', content=ctor('Paragraph', content=[ctor('Span', text='Verified explanation', bold=True)], StyleParams=ctor('StyleParams', color='#146C94', font_weight=700)))
        await inspect(target='signal')
        await update(target='signal', content=ctor('Metric', label='Signal', value='9007199254740993.0000000000000002', unit='mV', uncertainty='owner supplied +/-0.2', source='Lab A r7'))
        # Every inspect opens the saved native file through the public supported interface.
        final=await inspect()
        await inspect(target='signal')
        await inspect(target='zero')
        await inspect(target='note')
        digest=final['state_digest']
        await c.call('export_component', filename='component.json', output='component.html', expected_digest=digest)
        await c.call('export_component', filename='component.json', output='assets.html', expected_digest=digest, mode='assets')
        await c.call('export_component', filename='component.json', output='trial-fragment.html', expected_digest=digest, mode='fragment', include_assets=False)
        await c.call('create_component', filename='companion.json', spec=ctor('Text', id='companion', content=[ctor('Paragraph', content='Other component', id='note')]))
        companion=await c.call('inspect_component', filename='companion.json')
        await c.call('export_component', filename='companion.json', output='companion-fragment.html', expected_digest=companion['state_digest'], mode='fragment', include_assets=False)
        # Only trusted native Assets/Render output is concatenated by the host.
        assets=(out/'assets.html').read_text(encoding='utf8')
        first=(out/'trial-fragment.html').read_text(encoding='utf8')
        second=(out/'companion-fragment.html').read_text(encoding='utf8')
        (out/'embed.html').write_text('<!doctype html><html><head><meta charset="utf-8"><title>Laboratory components</title>'+assets+'</head><body>'+first+second+'</body></html>', encoding='utf8')
        (out/'refusals.json').write_text(json.dumps(refusals, indent=2),encoding='utf8')


if __name__ == '__main__':
    asyncio.run(main(Path(sys.argv[1]).resolve()))
