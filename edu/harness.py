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
            def EQ(expr, want):   # EQ('double(4)', 8): run the learner's code and compare
                try: got = eval(expr, ns)
                except Exception as e: raise AssertionError(m(f'{expr} stopped with {type(e).__name__}: {e}', f'{expr} stannade med {type(e).__name__}: {e}'))
                same = abs(got - want) < 1e-6 if isinstance(want, float) and isinstance(got, (int, float)) else got == want
                assert same, m(f'{expr} should give {want!r}, but gave {got!r}.', f'{expr} ska ge {want!r}, men gav {got!r}.')

            def HAS(*texts):
                for t in texts: assert str(t) in res['out'], m(f'The output should contain {t}', f'Utskriften ska innehålla {t}')

            def USES(*parts):
                for t in parts: assert t in src, m(f'Use {t} in your code.', f'Använd {t} i din kod.')

            def RAISES(expr, kind):
                try: eval(expr, ns)
                except kind: return
                except Exception as e: raise AssertionError(m(f'{expr} should raise {kind.__name__}, but raised {type(e).__name__}.', f'{expr} ska ge {kind.__name__}, men gav {type(e).__name__}.'))
                raise AssertionError(m(f'{expr} should raise {kind.__name__}.', f'{expr} ska ge {kind.__name__}.'))
            ns.update(out=res['out'], src=src, EQ=EQ, HAS=HAS, USES=USES, RAISES=RAISES)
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
