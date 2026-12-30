# Audit or build a library docs site

Use this when someone wants a library's documentation built, reorganized or checked. The work happens on files in the repository. Publishing, deploying or changing the hosting needs the person to name that action.

## Four kinds of page

- **Quick start:** one page from install to a first working result. It links onward and explains nothing in depth.
- **Learning path:** concepts in dependency order, so each page uses only ideas already taught.
- **Guides:** one task per page, such as "retry a flaky API". A guide links to concepts and reference instead of explaining them again.
- **Reference:** every public export, with its signature, options and errors. It matches the code, whether generated or written.

Each fact has one home, and other pages link to it. One topic per file keeps every home easy to find.

## Topic graph

Draw the graph before writing pages. Each line names a topic and what it needs.

```text
install                      needs nothing
client                       needs install
request                      needs client
errors                       needs request
retries                      needs request, errors
streaming                    needs request
guide: retry a flaky API     uses retries, errors
reference: createClient      home of every client option
```

A valid learning path places each topic after everything it needs: install, client, request, errors, retries, streaming. A cycle in the graph means a topic needs splitting.

## Steps

1. **Pin the code.** Record the version or commit the docs describe. Every later check runs against it.
2. **Discover every export.** Read the package's entry points and its declared exports, then every module they re-export. Done when the list matches what a consumer can import.
3. **Inventory the pages.** Tag each page with its kind and list the facts it states.
4. **Remove duplicates.** For each fact stated on more than one page, choose its home by kind: options in reference, task steps in guides, concepts in the learning path. Replace each other mention with a link.
5. **Measure coverage.** Every export has a reference entry, and every reference entry names a real export.
6. **Find drift.** Compare each documented signature and default with the pinned code. Record each mismatch with both values.
7. **Test examples.** Run each code example against the pinned version as a test or a runnable file, using the project's existing test runner. Mark any example that cannot run as untested.
8. **Check links and anchors.** Every internal link reaches a page, and every `#anchor` matches a heading on that page.
9. **Redirect moved URLs.** For every moved or renamed page, add a redirect from the old URL in the form the site generator already uses. Keep a table of old and new paths.

## Repair example

The quick start says `timeout` defaults to 30 seconds. The retries guide says 10 seconds. The pinned code sets `timeout: 10_000` in milliseconds.

- The `createClient` reference entry becomes the home: "`timeout`, milliseconds, default 10000".
- The quick start drops the stated default and links to that entry.
- The guide keeps its example, links to the same entry, and its example becomes a test against the pinned version.
- The guide moves from `/guides/retries` to `/guides/retry-a-flaky-api`, so the old path gets a redirect and a row in the table.

## Fallback

When examples cannot run in this session, mark each one untested and list it. When the site generator has no redirect support, return the table of old and new paths and leave each old page in place with a link to its new home.

## Check

The report lists these items for the pinned version:

- exports with no reference entry
- reference entries with no export
- drift mismatches, with both values
- facts stated in more than one place
- untested examples
- broken links and anchors
- moved URLs with no redirect

Each list is either empty or names the file and line.
