# Testing

Python 3.13 and the Lupa Lua 5.1 backend are used for portable checks.

```text
python -m pip install -r requirements-ci.txt
python Development/publication.py dependencies
python Development/publication.py ci
```

CI checks explicit publication inputs, installer roots, original-client TOCs, XML closure, Lua 5.1 syntax, deterministic/immutable archives and the behavioral commands declared in release-manifest.json. Cross-addon inputs are pinned by commit. Dependencies are checked out beside this repository under their canonical addon names.

Historical/native suites may additionally need the original WotLK ElvUI/FrameXML, old archives or private external data; these inputs are not bundled. Native UI cursor/render, protected combat behavior, cold login and raid/FPS acceptance remain separate checks. The publication workflow does not claim these from mocks.

Local performance RC: `python -B -m unittest discover -s Development -p test_lazy_documentation.py` proves cold metadata-only help, ten-language content and package failure/combat states. Additional behavior suites are listed in release-manifest.json. No native render/FPS/taint/server acceptance is inferred.


Guild diagnostics: `python -X utf8 -B Development/test_guild_diagnostics.py -v` loads the complete actual DataStore core and exercises the callback registered by OnEnable. Set DATASTORE_TEST_ARCHIVE to an installer ZIP to run the same tests against installer bytes. The optional Monitor interface is modeled without a mandatory cross-repository CI dependency. A separate local composition check uses the actual Monitor release. Captures contain completed callbacks only: a native read error retains the original exception and does not create a completed numeric sample.


Guild query regressions: `python -X utf8 -B Development/test_guild_diagnostics.py`, `python -X utf8 -B Development/test_roster_refresh.py`. Set GUILD_QUERY_TEST_ARCHIVE (DATASTORE_TEST_ARCHIVE for DataStore) to validate actual installer bytes.


Guild query regressions: `python -X utf8 -B Development/test_guild_diagnostics.py`, `python -X utf8 -B Development/test_roster_refresh.py`. Set GUILD_QUERY_TEST_ARCHIVE (DATASTORE_TEST_ARCHIVE for DataStore) to validate actual installer bytes.


Guild query regressions: `python -X utf8 -B Development/test_guild_diagnostics.py`, `python -X utf8 -B Development/test_roster_refresh.py`. Set GUILD_QUERY_TEST_ARCHIVE (DATASTORE_TEST_ARCHIVE for DataStore) to validate actual installer bytes.


Guild query regressions: `python -X utf8 -B Development/test_guild_diagnostics.py`, `python -X utf8 -B Development/test_roster_refresh.py`. Set GUILD_QUERY_TEST_ARCHIVE (DATASTORE_TEST_ARCHIVE for DataStore) to validate actual installer bytes.
