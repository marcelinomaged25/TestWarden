# Language adapters

`base.py` holds the `LanguageAdapter` protocol (report 7.4.1) and the neutral
types adapters exchange with the core. `registry.py` discovers adapters
through the `testwarden.languages` entry-point group (report 8.3.2) and
validates their manifests (report 8.3.3).

## This term: Python only

`python/` is the only built-in adapter this term (Python + pytest, per the
current project scope).

## Next term (placeholders, do not implement yet)

- `java/`: JavaAdapter, tree-sitter-java, JUnit 5, JaCoCo, PIT. The report's
  Appendix G has the agreed skeleton. Ships as the plug-in package
  `testwarden-lang-java` (report 8.4).
- `typescript/`: TypeScriptAdapter, tree-sitter-typescript, Jest or Vitest,
  c8, Stryker (report 8.3).

The language boundary check in CI (`.github/workflows/ci.yml`, report
Appendix H) keeps Java and TypeScript tool names out of the core: they are
allowed only inside this `languages/` package.
