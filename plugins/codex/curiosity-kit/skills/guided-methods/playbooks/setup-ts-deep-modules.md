# Set up deep-module enforcement for TypeScript packages

Use this to make dependency-cruiser fail a check when code reaches into another package's private files. Each package keeps one root public entry point. Its nested modules stay private to it.

Reading files and drafting config need only this request. Installing a package, creating or editing the config, adding fixtures and editing scripts or CI each need the person to name that action and file. When dependency-cruiser is missing, adding it is the person's decision, made with their own package manager.

## Steps

1. **Inspect conventions.** Read the workspace definition, every `tsconfig` that declares `paths` or `references`, and each package's `exports`, `main` and `types` fields. Find how packages import each other: scoped names, path aliases or relative paths. Done when a table lists each package, its public entry file and the specifier other packages use.
2. **Verify the local tool.** Confirm dependency-cruiser appears in the lockfile or dev dependencies. Where a shell is available and the person allows commands, read `npx --no-install depcruise --version` and `npx --no-install depcruise --help`, or call `./node_modules/.bin/depcruise` directly. Both forms run the installed copy and fail instead of downloading one. Done when the installed version is known and every option used below appears in that version's help or documentation. Leave out any option you cannot find there.
3. **Map public and private paths.** Public is the file each package's `exports` or `main` points to, such as `packages/ledger/src/index.ts`. Everything else under that package is private. Done when every package has its public paths listed.
4. **Write one rule per package.** Look for an existing `.dependency-cruiser.*` file first. When one exists, add these rules to its `forbidden` list, add only the options below that it lacks, keep everything else it holds, and use its file name in every later command. Otherwise create the file below. The `from.pathNot` keeps same-package internals allowed. The `to.path` covers the whole package folder, and the `to.pathNot` keeps the public entry open across packages.

```js
// .dependency-cruiser.cjs
module.exports = {
  forbidden: [
    {
      name: "ledger-private",
      comment: "Other packages import @acme/ledger through its root entry only.",
      severity: "error",
      from: { pathNot: "^packages/ledger/" },
      to: { path: "^packages/ledger/", pathNot: "^packages/ledger/src/index\\.ts$" },
    },
    {
      name: "billing-private",
      comment: "Other packages import @acme/billing through its root entry only.",
      severity: "error",
      from: { pathNot: "^packages/billing/" },
      to: { path: "^packages/billing/", pathNot: "^packages/billing/src/index\\.ts$" },
    },
    {
      name: "no-unresolvable",
      comment: "An import that cannot be resolved escapes every rule above.",
      severity: "error",
      from: {},
      to: { couldNotResolve: true },
    },
  ],
  options: {
    tsConfig: { fileName: "tsconfig.json" },
    tsPreCompilationDeps: true,
    doNotFollow: { path: "node_modules" },
  },
}
```

5. **Cover aliases, types and paths.** Rules judge the resolved file path, never the specifier. Point `tsConfig.fileName` at the config that carries your `paths`, so `@acme/ledger/src/rates` resolves to `packages/ledger/src/rates.ts`. Workspace symlinks resolve to the real package folder. `tsPreCompilationDeps` keeps `import type` lines visible, which the compiler would otherwise erase. Done when the reporter output lists resolved paths under `packages/` for every cross-package import.
6. **Name missing coverage and exceptions.** Coverage misses imports built from variables, files outside the scanned folders and packages whose entry resolves into `dist`. An `exports` field that blocks subpaths turns deep imports into unresolvable ones, which the last rule reports. Give each exception an exact `pathNot` entry and a comment naming its reason and removal condition. Done when every exception has both.
7. **Prove the rule with fixtures.** With permission, add temporary files under names no existing file uses. Every import must reach a real file and a name that file really exports, and every imported name must be used, so the compiler and `no-unresolvable` stay quiet and only the rule under test can fire. Here `postEntry` is exported by the ledger entry, `lineTotal` by `packages/billing/src/lines.ts` and `Rate` by `packages/ledger/src/rates.ts`. Swap in the real names from step 3.

```ts
// packages/billing/src/fixture-allowed.ts
import { postEntry } from "@acme/ledger"
import { lineTotal } from "./lines"
export const fixtureAllowed = [postEntry, lineTotal]
```

```ts
// packages/billing/src/fixture-forbidden.ts
import type { Rate } from "../../ledger/src/rates"
export type FixtureForbidden = Rate
```

When `tsconfig` paths let a subpath alias resolve, add a third fixture that reaches the same private file through the alias:

```ts
// packages/billing/src/fixture-forbidden-alias.ts
import type { Rate } from "@acme/ledger/src/rates"
export type FixtureForbiddenAlias = Rate
```

Run `npx --no-install depcruise --config .dependency-cruiser.cjs packages`. Expect `ledger-private` on each forbidden file, nothing on the allowed file and no `no-unresolvable` line. Delete the fixtures. Done when the result matches and the fixtures are gone.

8. **Wire into the existing check.** Read the CI workflow to find the script it runs, such as `"check": "tsc -b && vitest run"`. Propose `"check": "tsc -b && depcruise --config .dependency-cruiser.cjs packages && vitest run"`, then apply it only with permission. Done when the person's own check run passes without fixtures and, with the forbidden fixture back in place, gets past `tsc -b` and fails at the depcruise step under `ledger-private`.

## Rollback

Write the rollback before applying anything. Record the full original text of any existing config in the rollback note before editing it. Rollback restores the previous script line, puts that original config text back or deletes the config when this setup created it, deletes any fixtures, and removes dependency-cruiser only if this setup added it.

## Fallback

Without a shell, deliver the config, fixtures, script diff and rollback in the reply. Label each command not run and give its expected result.

## Check

Each forbidden fixture fails under `ledger-private` and nothing else, the allowed fixture passes, `no-unresolvable` reports nothing, and the summary line's module count roughly matches the number of TypeScript files in `packages/`.
