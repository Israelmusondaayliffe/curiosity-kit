# Migrate test casts to shoehorn

Use this when someone wants the type assertions in their TypeScript tests replaced with `fromPartial` or `fromAny` from `@total-typescript/shoehorn`. The goal is honest fixtures and unchanged test behavior. The work covers only the test files the person names, and only the casts that build fixtures. Production code and every other cast stay as they are.

## Authority

Reading the tests and proposing changes need no permission. Editing files needs the person to name the files or the folder. Adding the package is a dependency change. Ask for it separately, and use the package manager the project's lockfile shows.

## Steps

1. **Inventory.** List every assertion in the scoped tests: `as X`, `as unknown as X`, `as any` and `<X>value`. For each one, record the file, the line, the target type and what the code under test reads from the value. Done when every assertion has a row.
2. **Classify each row.**
   - **Real fixture:** the behavior under test depends on fields the cast leaves out, or on a class instance, a method or a prototype. Build a full value, or use a factory the project already has.
   - **fromPartial:** the fixture is honestly incomplete. It holds only the fields the test needs, and each of those fields has the right type.
   - **fromAny:** the test deliberately passes something outside the shape, such as a wrong type to exercise a guard. Add a one-line comment that gives the reason.
   - **Leave:** the cast does not build a fixture. Examples are narrowing a result or `as const`.
3. **Verify the installed package.** Open its type declarations in the project's installed dependencies. Confirm the export names and parameter types, and confirm that each function returns the target type. Then open the compiled JavaScript of the same installed package and confirm that each function returns its argument unchanged. When the installed version differs from this playbook, follow the installed version.
4. **Edit one file at a time.** Replace each cast and import the helper. Keep the test name and its assertions exactly as they were.
5. **Run the checks.** Run the type check and test commands that the project's own scripts define. Done when the same tests pass and the type check reports no new errors.

## Worked example

`greet(user)` returns `"Hi " + user.name`. The `User` type has ten fields.

Before:

```ts
const user = { name: "Ada" } as unknown as User
expect(greet(user)).toBe("Hi Ada")
```

After:

```ts
import { fromPartial } from "@total-typescript/shoehorn"

const user = fromPartial<User>({ name: "Ada" })
expect(greet(user)).toBe("Hi Ada")
```

The first paired failure shows what the change buys. The old cast lets a typo through:

```ts
const user = { nmae: "Ada" } as unknown as User
// compiles, then the test fails with "Hi undefined"
```

With `fromPartial<User>({ nmae: "Ada" })`, the type check rejects `nmae` as an unknown property before the test runs.

The second paired failure shows the limit. `shippingLabel(user)` reads `user.address.city`. A partial fixture without `address` passes the type check and then throws at runtime. That row needs a real fixture, so build `address` in full or use the project's user factory.

## Fallback

When the package cannot be added, or editing is not authorized, return the classified inventory and the exact replacement lines in the reply as suggestions, not applied. When a row's target type cannot be read, list it as unresolved and leave its cast in place.

## Check

- The row count before the migration equals the replaced rows plus the rows kept on purpose.
- Every replaced row's test still passes with the same assertions.
- Every `fromAny` has its reason comment.
- No file outside the named scope changed.
