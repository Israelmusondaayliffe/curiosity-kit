## Saved research library
Use research_store.py with --root set to the library the user named. Run validate on new input before you run ingest or import. These commands only read: list, show, search, corpus search, delta, freshness and watch list. These write: ingest, import, corpus index and each watch change. Every watch change needs the current --expected-revision, so a stale view is refused. brief, export and library-export write to --out. Use --visibility private unless the user asks for public. Check by running show or search for the changed item. New research uses last30days.py.

Keep a [research record](../assets/research-record.example.json) for findings. Only a requested watch uses [watch state](../assets/watch-state.example.json). It never starts a schedule.
