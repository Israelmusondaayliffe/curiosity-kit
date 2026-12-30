# Contracts for exported surfaces

Read this when a change touches anything another module, package or program imports, calls or parses. That includes exported functions and types, CLI flags and output, HTTP routes, file formats and config keys.

## What counts as public

The public surface is what the language and package metadata let a consumer reach, plus anything an observed caller already depends on.

- **TypeScript and JavaScript:** the `exports` map in `package.json`. Unlisted paths are private, even where a resolver that ignores `exports` can still reach them.
- **Python:** names in `__all__`, or names without a leading underscore.
- **Go:** capitalized identifiers. A package under `internal/` is private to its parent.
- **Rust:** `pub` items reachable from the crate root. `pub(crate)` is private.
- **Java:** public types in packages that `module-info.java` exports, when it exists.

## Compatibility

For each touched export, decide whether existing consumers keep working unchanged.

- **Breaking:** removing or renaming, a new required parameter, accepting less input, a changed default, a new error type or exit code, or a changed output that scripts parse.
- **Usually safe:** a new export, a new optional parameter with the old default, or accepting more input.

In TypeScript, adding a member to an exported union breaks consumers that switch over it exhaustively, even though it looks additive.

## Migration

When a breaking change has consumers outside the repository:

1. Add the new form beside the old one.
2. Make the old form call the new one and mark it deprecated the language's way: `/** @deprecated */`, `warnings.warn(..., DeprecationWarning)`, a `// Deprecated:` comment in Go, or `#[deprecated]` in Rust.
3. Remove the old form in a later change the user requests, after its known consumers have moved. Under semantic versioning, that removal is a major version.

## Example: a TypeScript boundary

`@acme/limits` parses the delay-seconds form of an HTTP `Retry-After` header. This example handles only that numeric form. An HTTP date, the header's other form, returns `not-a-number`, and the caller falls back. Its whole boundary is one entry point.

The numeric contract is a whole number of seconds written as ASCII digits, with optional surrounding whitespace. The result is in milliseconds and must be a safe integer. Any value above `9007199254740` seconds is therefore `out-of-range`, never a rounded or infinite number of milliseconds.

`packages/limits/package.json`:

```json
{
  "name": "@acme/limits",
  "type": "module",
  "exports": {
    ".": { "types": "./dist/index.d.ts", "default": "./dist/index.js" }
  }
}
```

`packages/limits/src/index.ts`:

```ts
export type RetryDelay =
  | { ok: true; ms: number }
  | { ok: false; reason: "negative" | "not-a-number" | "out-of-range" };

export function parseRetryAfter(raw: string): RetryDelay {
  const text = raw.trim();
  if (/^-\d+$/.test(text)) return { ok: false, reason: "negative" };
  if (!/^\d+$/.test(text)) return { ok: false, reason: "not-a-number" };
  const ms = Number(text) * 1000;
  return Number.isSafeInteger(ms) ? { ok: true, ms } : { ok: false, reason: "out-of-range" };
}
```

The real consumer, `apps/worker/src/backoff.ts`:

```ts
import { parseRetryAfter } from "@acme/limits";

export function nextDelay(header: string | null, fallbackMs = 1000): number {
  if (header === null) return fallbackMs;
  const delay = parseRetryAfter(header);
  return delay.ok ? delay.ms : fallbackMs;
}
```

- **Public import rule.** Consumers import only `@acme/limits`. The `exports` map declares every other path private, including `@acme/limits/dist/index.js`. Node and export-aware TypeScript refuse such paths. A relative path into the package, a `paths` alias or a resolver that ignores `exports` still reaches the files. The map states the rule, and the control below checks the routes that honor it.
- **Export-aware settings.** The import rule binds the worker only when its TypeScript resolves through `exports`. Read the resolved settings with the compiler the project already installed, such as `node_modules/.bin/tsc --showConfig -p apps/worker` run from the repository root. In a workspace where only the worker installs TypeScript, run `node_modules/.bin/tsc --showConfig -p .` from `apps/worker`. When no installed compiler is found, report the settings as unread and fetch none. The rule holds when `moduleResolution` is `node16`, `nodenext` or `bundler`, or when `module` is `node16`, `node18`, `node20` or `nodenext` with no `moduleResolution` override. `node`, also called `node10`, and `classic` ignore `exports`. So does `resolvePackageJsonExports` set to `false`, whatever the other settings. A compiler that rejects one of these values cannot apply it, so report that limitation with the compiler's own message. Report any gap, and switch to `nodenext` or another export-aware setting only with the user's agreement.
- **Consumer proof.** Build the package, then run the worker's own typecheck and tests through the scripts the workspace defines, such as `npm run build -w packages/limits`, then `npm run typecheck -w apps/worker` and `npm test -w apps/worker`. The worker resolves the package by name, as it does in production. The build writes `dist`, so run it only where the request allows that write. On supplied material to review, run nothing and report these checks as not run.
- **Special, malformed and out-of-range input.** `Retry-After: 0` means retry now. The worker test asserts that `nextDelay("0")` returns `0`, that `nextDelay("1.5")` and `nextDelay("-5")` return `1000`, that `nextDelay("9007199254740")` returns `9007199254740000`, and that `nextDelay("9007199254741")` returns `1000` because its milliseconds would exceed the safe integer range. The package's own test, run with `npm test -w packages/limits`, asserts that `parseRetryAfter("9".repeat(400))` gives `{ ok: false, reason: "out-of-range" }`. Without the range check, that input produced `{ ok: true, ms: Infinity }`, a false success. A consumer written as `(delay.ok && delay.ms) || fallbackMs` returns 1000 for `"0"`, so this input separates correct code from plausible code.
- **Union change.** `"out-of-range"` adds a member to an exported union. This worker reads only `ok` and keeps working. A consumer that switches over `reason` exhaustively breaks, so class the change for each consumer as Compatibility describes.
- **Import rule control.** This control writes two probe files. It runs only where the request allows writes, and only inside an isolated checkout that already holds the built package and the installed dependencies, as [verification.md](verification.md) describes. A fresh checkout usually lacks the ignored `node_modules`. Install nothing there. Report the control as not run with that reason, and do the same on supplied material to review. Live worker files stay untouched.
- **Positive and negative imports.** In a new directory inside the worker package of that checkout, so resolution sees the package as the worker does, place `public.mts`, which imports `parseRetryAfter` from `@acme/limits`, and `forbidden-import.mts`, which imports only `@acme/limits/dist/index.js` under its own binding. Compile just those two files with that checkout's installed compiler and `--noEmit`. Pass the worker's resolved `module` value, and its `moduleResolution` value when it sets one. Then, from the same directory, have Node import each specifier once. Run each step once and record its exit status, standard output and standard error separately.
- **Expected results.** The compile reports exactly one error, `error TS2307: Cannot find module '@acme/limits/dist/index.js' or its corresponding type declarations.`, located in `forbidden-import.mts`. The public runtime import yields `parseRetryAfter` as a `function`. The deep runtime import fails with `ERR_PACKAGE_PATH_NOT_EXPORTED`. Any other diagnostic, an error in `public.mts`, or `ERR_MODULE_NOT_FOUND` leaves the rule unproven. That last result usually means the probe location cannot see the package. The isolated checkout is discarded whole afterwards, so nothing in the live tree depends on a cleanup step that follows an expected failure.

The example uses only the project's existing TypeScript, Node runtime and test runner, and fetches or installs nothing.

Done when every touched export is classed breaking or safe, each breaking one has a migration or the user's agreement, the worker's own typecheck and tests pass, and the import control shows the exact diagnostic and the runtime denial while the public import works. Any of these that could not run is reported as not run, with its reason, and the import rule is then not called proven.
