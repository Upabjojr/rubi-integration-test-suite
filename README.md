# rubi-integration-test-suite

The Rubi *MathematicaSyntaxTestSuite* translated to SymPy: 66k+ integral test
cases as `RubiTestSuiteCase` objects (integrand, variable, expected
antiderivative, Rubi step count), plus the generator that produced them and a
runner that drives the `rubi-integrate` package over the corpus.

> **⚠️ Experimental** — this package is under active development; layout and
> content may change without notice. Version 0.0.1 is a pre-alpha snapshot and
> has not been published to PyPI yet.

- `rubi_integration_test_suite/` — the generated corpus modules
- `generator_for_rubi_test_suite.py` — regenerates them from the Mathematica
  test-suite sources (needs the `generator` extra: `sympy-wolfram`)
- `rubi_test_suite_runner.py` — runs `rubi-integrate` over the corpus (needs
  the `runner` extra: `rubi-integrate`)

## Regenerating the corpus

```console
git clone https://github.com/RuleBasedIntegration/MathematicaSyntaxTestSuite
python generator_for_rubi_test_suite.py \
    --rubi-mathematica-test-suite-path MathematicaSyntaxTestSuite
```

Expected answers are emitted as plain SymPy: Mathematica heads are translated by
`sympy-wolfram` (`Gamma[a, z]` → `uppergamma(a, z)`, `ProductLog` → `LambertW`,
`HypergeometricPFQ` → `hyper`, …), so the generated modules depend only on
`sympy`. Pass `--keep-wolfram-nodes` to keep `sympy_wolfram`'s deferred nodes
(`Gamma(a, z)`, `ProductLog(z)`, …) instead; the modules then import
`sympy_wolfram` at load time.

Each case is `RubiTestSuiteCase(integrand, variable, num_steps, integral)`; where
the Mathematica source lists a fifth element — an alternative form of the
antiderivative — it is kept as `alternative_integral` (`None` otherwise).

Heads with no SymPy counterpart stay as undefined functions: Rubi's no-result
markers `Unintegrable`, `CannotIntegrate` and an unevaluated `Int`, and the
arbitrary functions (`F`, `F0`, and `f`, `g`, `u` in the formal-derivative problems) some problems integrate against.

## License

MIT (Copyright (c) 2026 Francesco Bonazzi) for the Python port. The Rubi-derived
content (rules / test corpus) originates from [Rubi](https://rulebasedintegration.org)
by Albert Rich, whose MIT license is reproduced in full in `LICENSE`.
