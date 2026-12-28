import ast, inspect, io, os, sys, tempfile, traceback


async def lab_run(src, check, lang='en'):
    """Run the learner's code, then the checks in the same names. Used in the browser and by test.py."""
    m = lambda en, sv: sv if lang == 'sv' else en
    buf, keep, ns = io.StringIO(), (sys.stdout, sys.stderr), {'__name__': '__main__'}
    res = {'out': '', 'error': None, 'line': None, 'ok': None, 'msg': None}

    def no_input(*a): raise RuntimeError(m('input() does not work here. Give the value to a variable instead.', 'input() fungerar inte här. Ge värdet till en variabel i stället.'))

    async def go(text, name):
        r = eval(compile(text, name, 'exec', flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT), ns)
        if inspect.isawaitable(r): await r
    ns['input'] = no_input
    os.chdir(tempfile.mkdtemp())
    sys.stdout = sys.stderr = buf
    try:
        try:
            await go(src, 'your code')
        except SystemExit:
            pass
        except BaseException as e:
            res['error'] = ''.join(traceback.format_exception_only(e)).strip().splitlines()[-1]
            res['line'] = e.lineno if isinstance(e, SyntaxError) else next((f.lineno for f in reversed(traceback.extract_tb(e.__traceback__)) if f.filename == 'your code'), None)
        res['out'] = buf.getvalue()[:20000]
        if check and not res['error']:
            ns.update(out=res['out'], src=src)
            try:
                await go(check, 'check')
                res['ok'] = True
            except AssertionError as e:
                res['ok'], res['msg'] = False, str(e) or m('Not right yet.', 'Inte rätt än.')
            except NameError as e:
                res['ok'], res['msg'] = False, f'{e}. ' + m('Did you use the name from the task?', 'Använde du namnet från uppgiften?')
            except BaseException as e:
                res['ok'], res['msg'] = False, m('The check stopped with', 'Kontrollen stannade med') + f' {type(e).__name__}: {e}'
    finally:
        sys.stdout, sys.stderr = keep
    return res
