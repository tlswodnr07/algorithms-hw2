# Repository instructions

- Implement the URL shortener using only the Python standard library.
- In `src/`, do not use `dict`, `set`, or Python's built-in `hash()` function. Use the
  project's explicit hash-table implementations instead.
- Generate short codes from monotonically increasing integer IDs encoded as base62.
  Never derive codes from URLs or hash values.
- Keep behavior aligned with `SPEC.md`, validate user input, and escape user-provided
  text before including it in HTML.
- Do not weaken or alter tests to make an implementation pass. Add focused tests for
  new behavior and run `make test` after code changes.
- Keep Git work on `feature/<issue>-<short-name>` branches, merge completed work into
  `develop`, and use commit messages in the form `Step N: description (#issue)`.

- When reviewing code for rule violations, check `src/` for dict and set literals,
  comprehensions, constructors, and calls to the built-in `hash()`. Check that
  `Shortener` still encodes a sequential ID and that the server escapes URL text
  before rendering HTML. Report findings by file and line and fix only confirmed
  violations.
- Run `make test` before merging a feature branch into `develop`.
