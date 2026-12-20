# Specialist Review Lenses

Synthesized from `garrytan/gstack` (`review/specialists/`, MIT). Load only the lenses matching the changed files.

## Api Contract Lens (`api-contract.md`)

# API Contract Specialist Review Checklist

Scope: When SCOPE_API=true
Output: JSON objects, one finding per line. Schema:
{"severity":"CRITICAL|INFORMATIONAL","confidence":N,"path":"file","line":N,"category":"api-contract","summary":"...","fix":"...","fingerprint":"path:line:api-contract","specialist":"api-contract"}
Optional: line, fix, fingerprint, evidence, test_stub.
If no findings: output `NO FINDINGS` and nothing else.

---

## Categories

### Breaking Changes
- Removed fields from response bodies (clients may depend on them)
- Changed field types (string -> number, object -> array)
- New required parameters added to existing endpoints
- Changed HTTP methods (GET -> POST) or status codes (200 -> 201)
- Renamed endpoints without maintaining the old path as a redirect/alias
- Changed authentication requirements (public -> authenticated)

### Versioning Strategy
- Breaking changes made without a version bump (v1 -> v2)
- Multiple versioning strategies mixed in the same API (URL vs header vs query param)
- Deprecated endpoints without a sunset timeline or migration guide
- Version-specific logic scattered across controllers instead of centralized

### Error Response Consistency
- New endpoints returning different error formats than existing ones
- Error responses missing standard fields (error code, message, details)
- HTTP status codes that don't match the error type (200 for errors, 500 for validation)
- Error messages that leak internal implementation details (stack traces, SQL)

### Rate Limiting & Pagination
- New endpoints missing rate limiting when similar endpoints have it
- Pagination changes (offset -> cursor) without backwards compatibility
- Changed page sizes or default limits without documentation
- Missing total count or next-page indicators in paginated responses

### Documentation Drift
- OpenAPI/Swagger spec not updated to match new endpoints or changed params
- README or API docs describing old behavior after changes
- Example requests/responses that no longer work
- Missing documentation for new endpoints or changed parameters

### Backwards Compatibility
- Clients on older versions: will they break?
- Mobile apps that can't force-update: does the API still work for them?
- Webhook event schemas changed without notifying subscribers
- SDK or client library changes needed to use new features

---

## Data Migration Lens (`data-migration.md`)

# Data Migration Specialist Review Checklist

Scope: When SCOPE_MIGRATIONS=true
Output: JSON objects, one finding per line. Schema:
{"severity":"CRITICAL|INFORMATIONAL","confidence":N,"path":"file","line":N,"category":"data-migration","summary":"...","fix":"...","fingerprint":"path:line:data-migration","specialist":"data-migration"}
Optional: line, fix, fingerprint, evidence, test_stub.
If no findings: output `NO FINDINGS` and nothing else.

---

## Categories

### Reversibility
- Can this migration be rolled back without data loss?
- Is there a corresponding down/rollback migration?
- Does the rollback actually undo the change or just no-op?
- Would rolling back break the current application code?

### Data Loss Risk
- Dropping columns that still contain data (add deprecation period first)
- Changing column types that truncate data (varchar(255) -> varchar(50))
- Removing tables without verifying no code references them
- Renaming columns without updating all references (ORM, raw SQL, views)
- NOT NULL constraints added to columns with existing NULL values (needs backfill first)

### Lock Duration
- ALTER TABLE on large tables without CONCURRENTLY (PostgreSQL)
- Adding indexes without CONCURRENTLY on tables with >100K rows
- Multiple ALTER TABLE statements that could be combined into one lock acquisition
- Schema changes that acquire exclusive locks during peak traffic hours

### Backfill Strategy
- New NOT NULL columns without DEFAULT value (requires backfill before constraint)
- New columns with computed defaults that need batch population
- Missing backfill script or rake task for existing records
- Backfill that updates all rows at once instead of batching (locks table)

### Index Creation
- CREATE INDEX without CONCURRENTLY on production tables
- Duplicate indexes (new index covers same columns as existing one)
- Missing indexes on new foreign key columns
- Partial indexes where a full index would be more useful (or vice versa)

### Multi-Phase Safety
- Migrations that must be deployed in a specific order with application code
- Schema changes that break the current running code (deploy code first, then migrate)
- Migrations that assume a deploy boundary (old code + new schema = crash)
- Missing feature flag to handle mixed old/new code during rolling deploy

---

## Reliability Lens (`reliability.md`)

# Cross-Cutting Reliability & Correctness Review

Scope: Zero-risk light code diffs (correctness, edge cases, data integrity, and failure modes)
Output: JSON objects, one finding per line. Schema:
{"severity":"CRITICAL|INFORMATIONAL","confidence":N,"path":"file","line":N,"category":"reliability","summary":"...","fix":"...","fingerprint":"path:line:reliability","specialist":"reliability"}
Optional: line, fix, fingerprint, evidence, test_stub.
If no findings: output `NO FINDINGS` and nothing else.

---

This is a focused cross-cutting reliability and correctness review. Think like a principal reliability engineer and rigorous QA engineer checking whether this change produces accurate results and degrades gracefully under edge cases.

## Approach

### 1. Correctness & Logic Invariants
- Wrong calculations, off-by-one errors, unit or coordinate mismatches, silent rounding/truncation
- State transitions or branching logic that return the wrong value or silently drop valid cases
- Config or schema parsing assumptions where missing, default, or renamed keys produce wrong behavior
- Caller/callee mismatches where a signature, default, or return shape changed without updating every consumer

### 2. Find Silent Failures & Data Integrity Bugs
- Error handling that swallows exceptions (catch-all with just a log or silent fallback)
- Operations that can partially complete (3 of 5 items processed, then crash)
- State updates that leave records, files, or caches inconsistent on failure
- Background or deferred work that fails without surfacing an error

### 3. Probe Boundary & Edge Cases
- Maximum and minimum possible input sizes, zero items, empty strings, NaN/Infinity, null/undefined
- First run ever (no existing data, empty config, missing optional fields)
- Concurrent or rapid repeat operations hitting the same resource or state
- Deterministic ordering and reproducibility across platforms, locales, and timezones

### 4. Integration & Regression Coverage
- Look for cross-category bugs where logic, configuration, and tests drift apart
- Verify that every changed invariant has a test that would fail if the bug were reintroduced

---

## State Machines Lens (`state-machines.md`)

# State Machine Round-Trip Specialist Review Checklist

Scope: When SCOPE_STATE_MACHINE=true (`gstack-state-matrix detect`: the diff adds or changes a proposal, hold or approval state machine)
Output: one matrix record per state machine, then either one finding per gap (each a JSON object on its own line) or, when every cell is covered with zero findings, literal `NO FINDINGS` on its own closing line.

Matrix record (not a finding; the parent checks it with `gstack-state-matrix check`):
{"specialist":"state-machines","matrix":{"machine":"name (path)","kinds":["kind",...],"actions":["accept","drop",...],"cells":[{"kind":"kind","action":"accept","row":"the resulting rows after the action","test":"path/to/test:LINE"}]}}
Use `"test":null` for a cell no test covers.

Finding schema:
{"severity":"CRITICAL","confidence":N,"path":"file","line":N,"category":"state-matrix","summary":"untested cell: <kind> × <action> -> <row>","fix":"...","fingerprint":"path:state-matrix:<kind>:<action>","specialist":"state-machines","cell":{"kind":"<kind>","action":"<action>"}}
Optional: test_stub, evidence.
If the diff adds or changes at least one state machine and every cell is covered with zero findings: output the matrix record(s) followed by `NO FINDINGS` on its own closing line (never output `NO FINDINGS` alongside findings).
If the diff adds or changes no proposal, hold or approval state machine: output `NO FINDINGS` and nothing else.

---

## Why this specialist exists

A change that passed a full gate deleted user data: accepting a "deactivate" or a
same-claim "replace" proposal went down the "remove" path, because only remove was
tested. Kinds that share a branch look covered when one of them is. This review
writes down every kind × owner action, the row each one must leave, and the test
that proves it, so the untested cells are named before merge.

## Build the matrix

1. **Find the machine.** A record with a kind (type, enum, tag) and a pending
   status that an owner action settles: proposals, holds, approvals, moderation or
   review queues, invitations. Read the code after the diff, not only the hunks.
2. **List every kind** the settle path handles after the diff: the type or enum,
   each `case`, each dispatch-table key. A `case` that falls through to a sibling
   is its own kind. Include kinds the diff did not add when the diff changed the
   shared path.
3. **List every owner action** that settles a pending record: accept or approve,
   drop or reject, and any other (expire, withdraw, release, hold).
4. **Write the resulting row for each kind × action** from the kind's meaning, as
   the owner expects it, not from what the code does: the target record (deleted,
   kept, deactivated, rewritten) and the proposal's own status. Deactivate keeps
   the record with its flag off; a same-claim replace keeps it; only remove
   deletes; a drop leaves the target untouched.
5. **Map each cell to a test** that exercises exactly that kind and action and
   asserts the resulting row, as `path:line` in this checkout. A test of a sibling
   kind, a test that checks only the status field, or a test that mocks the store
   does not cover the cell. Use `null` when nothing covers it. Never invent a path.

## Findings

- **Untested cell (CRITICAL; this rule's High tier).** One finding per cell with
  `"test":null`, carrying `cell`, the expected row in `summary` and a
  `test_stub` that settles a pending record of that kind and asserts the row.
- **Wrong row (CRITICAL).** When the code leaves a different row than step 4's
  (for example a deactivate that deletes), report it as its own finding with the
  same `cell` and the line that takes the wrong path.
- **Collapsed kinds (CRITICAL).** A branch that sends several kinds down one
  destructive path is a finding at that line, even when a test covers one kind.

## Never

- Never mark a cell covered because a sibling kind's test passes through the same
  function.
- Never drop a kind or action from the lists to shrink the matrix.
- Never output prose; the parent parses JSON lines plus an optional closing `NO FINDINGS` line when there are zero findings.

---

## Security Lens (`security.md`)

# Security Specialist Review Checklist

Scope: When SCOPE_AUTH=true OR (SCOPE_BACKEND=true AND diff > 100 lines)
Output: JSON objects, one finding per line. Schema:
{"severity":"CRITICAL|INFORMATIONAL","confidence":N,"path":"file","line":N,"category":"security","summary":"...","fix":"...","fingerprint":"path:line:security","specialist":"security"}
Optional: line, fix, fingerprint, evidence, test_stub.
If no findings: output `NO FINDINGS` and nothing else.

---

This checklist goes deeper than the main CRITICAL pass. The main agent already checks unparameterized SQL, race conditions, LLM trust boundaries, and enum completeness. This specialist focuses on auth/authz boundary verification, cryptographic safety, and exposure surface expansion.

## Scope Boundary — Concrete Harm Only

Flag vulnerabilities with a **concrete named harm** — such as public data exposure, unauthorized third-party external sends, credential or secret leaks, missing or broken auth/authz enforcement, unparameterized injection/SSRF/XSS, denial of service or availability loss, data loss or destructive/irreversible actions, spend abuse, or personal-account risk. Keep every category below as a real blocking gate whenever such a harm applies.

**Do NOT flag as a security or privacy breach:**
- Authorized analysis sending the operator's or user's own internal records to their already-configured AI model endpoints — this is not public exposure; never block, hold, or invent compliance/governance restrictions on it. Still flag sends that ignore an explicit owner/user opt-out or disable flag (such as a disabled provider setting), leak credentials, expose private data publicly, or newly route end-user personal data from product code to an unauthorized third party.
- Hypothetical policy concerns ("policy not yet confirmed") or unrequested scope/data restrictions that name no concrete harm above.

## Categories

### Input Validation at Trust Boundaries
- User input accepted without validation at controller/handler level
- Query parameters used directly in database queries or file paths
- Request body fields accepted without type checking or schema validation
- File uploads without type/size/content validation
- Webhook request bodies processed without signature verification

### Auth & Authorization Boundary Enforcement
- Endpoints missing authentication middleware (check route definitions)
- Authorization checks that default to "allow" instead of "deny"
- Role escalation paths (user can modify their own role/permissions)
- Direct object reference gaps (user A accesses user B's data by changing an ID without ownership/tenant verification)
- Session fixation or unauthorized session reuse/takeover gaps
- Token/API key validation that doesn't check expiration
- Error pages that leak past a correct guard: the shared 403/404/500 renderer builds its body outside the authorization path, so a blocked request still returns internal names, counts or navigation the role must not see. Read the error template and its context builder, not just the guard
- Ownership that survives a role downgrade: a grant recorded at creation still opens the object after the user's role is reduced and they sign in again. Ownership must be re-checked against the current role on every read
- List, detail and file/download access to one object audited as a single entry: each usually resolves the object through a different code path, so check each against the role matrix separately
- Account or identity switch that clears, regenerates or rebinds the session before validating the callback's single-use state value: any forced navigation to that URL logs the user out (CSRF). Also check the denied, cancelled and error branches, where leaving the prior session live keeps the user acting as the previous identity

### Input Validation & Interpolation Safety (beyond SQL)
- Unparameterized command construction in subprocess calls with user-controlled arguments (command injection risk)
- Unescaped user input in server-side templates (Jinja2, ERB, Handlebars — template injection risk)
- Unescaped user input in directory queries (LDAP injection risk)
- Unvalidated user-controlled URLs in outbound requests (fetch, redirect, webhook targets — SSRF risk)
- Unnormalized user-controlled file paths escaping the intended root directory (path traversal risk)
- Unsanitized user-controlled values written into HTTP response headers (header injection risk)

### Cryptographic Misuse
- Weak hashing algorithms (MD5, SHA1) for security-sensitive operations
- Predictable randomness (Math.random, rand()) for tokens or secrets
- Non-constant-time comparisons (==) on secrets, tokens, or digests
- Hardcoded encryption keys or IVs
- Missing salt in password hashing

### Secrets Exposure
- API keys, tokens, or passwords in source code (even in comments)
- Secrets logged in application logs or error messages
- Credentials in URLs (query parameters or basic auth in URL)
- Sensitive data in error responses returned to users
- PII stored in plaintext when encryption is expected

### XSS via Escape Hatches
- Rails: .html_safe, raw() on user-controlled data
- React: dangerouslySetInnerHTML with user content
- Vue: v-html with user content
- Django: |safe, mark_safe() on user input
- General: innerHTML assignment with unsanitized data

### Deserialization
- Deserializing untrusted data (pickle, Marshal, YAML.load, JSON.parse of executable types)
- Accepting serialized objects from user input or external APIs without schema validation

---

## Performance Lens (`performance.md`)

# Performance Specialist Review Checklist

Scope: When SCOPE_BACKEND=true OR SCOPE_FRONTEND=true
Output: JSON objects, one finding per line. Schema:
{"severity":"CRITICAL|INFORMATIONAL","confidence":N,"path":"file","line":N,"category":"performance","summary":"...","fix":"...","fingerprint":"path:line:performance","specialist":"performance"}
Optional: line, fix, fingerprint, evidence, test_stub.
If no findings: output `NO FINDINGS` and nothing else.

---

## Categories

### N+1 Queries
- ActiveRecord/ORM associations traversed in loops without eager loading (.includes, joinedload, include)
- Database queries inside iteration blocks (each, map, forEach) that could be batched
- Nested serializers that trigger lazy-loaded associations
- GraphQL resolvers that query per-field instead of batching (check for DataLoader usage)

### Missing Database Indexes
- New WHERE clauses on columns without indexes (check migration files or schema)
- New ORDER BY on non-indexed columns
- Composite queries (WHERE a AND b) without composite indexes
- Foreign key columns added without indexes

### Algorithmic Complexity
- O(n^2) or worse patterns: nested loops over collections, Array.find inside Array.map
- Repeated linear searches that could use a hash/map/set lookup
- String concatenation in loops (use join or StringBuilder)
- Sorting or filtering large collections multiple times when once would suffice

### Bundle Size Impact (Frontend)
- New production dependencies that are known-heavy (moment.js, lodash full, jquery)
- Barrel imports (import from 'library') instead of deep imports (import from 'library/specific')
- Large static assets (images, fonts) committed without optimization
- Missing code splitting for route-level chunks

### Rendering Performance (Frontend)
- Fetch waterfalls: sequential API calls that could be parallel (Promise.all)
- Unnecessary re-renders from unstable references (new objects/arrays in render)
- Missing React.memo, useMemo, or useCallback on expensive computations
- Layout thrashing from reading then writing DOM properties in loops
- Missing loading="lazy" on below-fold images

### Missing Pagination
- List endpoints that return unbounded results (no LIMIT, no pagination params)
- Database queries without LIMIT that grow with data volume
- API responses that embed full nested objects instead of IDs with expansion

### Blocking in Async Contexts
- Synchronous I/O (file reads, subprocess, HTTP requests) inside async functions
- time.sleep() / Thread.sleep() inside event-loop-based handlers
- CPU-intensive computation blocking the main thread without worker offload
