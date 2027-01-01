# LEAN_PIPELINE.md — The Staged Translation Pipeline, and What It Does Not Claim

*Repository: wuzbak/Unitary-Manifold-*
*Subsystem: `src/lib/lean4/` in the AxiomZero webspace*
*Status: implemented and self-tested in the browser; translated fragments are not yet compiled by Lean*
*Companion issue: #1388 — the open gap*

---

## Purpose

This document records what the Lean translation pipeline actually does, language by language, and states plainly what it does not establish. It exists because the pipeline is easy to over-read: it produces Lean text, and Lean text looks like proof.

Three claims are made here and no more:

1. A program in the supported subset survives the journey from its source language to Lean with its structure intact, and that survival is checked by comparison rather than asserted.
2. Every construct outside the subset is refused with a line number and a reason, never dropped silently.
3. Where the source and target semantics genuinely diverge, the divergence is named and travels with the translation.

No claim is made that any emitted Lean elaborates, that any theorem holds, or that a translated theorem statement is a theorem. Section 8 sets that boundary out in full.

---

## 1. Two Lean pipelines, not one

The repository and the webspace both contain something called a Python→Lean pipeline. They are not the same instrument and must not be read as one.

| | Repository bridge | Webspace translator |
|---|---|---|
| Location | `src/core/lean_python_bridge_ir.py`, `src/core/lean_python_closure_pipeline.py` | `src/lib/lean4/` |
| What it is | A contract and governance layer | A source-to-source translator |
| Unit of work | A named traceability unit (`unit_id`) | A function in a source file |
| Input | Declared metadata for a proof unit | Program text in nine languages |
| Output | Obligations, and a promotion decision | Lean text, plus gaps |
| Verdict source | Checks the Lean version against the pin, then runs `lake build` for the obligation's exact module after checking its source path/hash and a failing negative control | Its own second kernel; no Lean compiler |
| Real Lean? | Yes for a native repository source when local verification succeeds; no when the toolchain or receipt is missing | No — except one hardcoded file (section 7.3) |

The repository's `lean_python_bridge_ir.py` (265 lines) is headed "Deterministic Python↔Lean bridge contracts for proof-foundry units" and exposes `build_formal_unit_ir`, `build_python_lean_bridge_contract` and `get_python_lean_bridge_contract`. It names `leanclient_lsp` and `leaninteract_repl` as backends in `_BACKEND_COMPARISON`; it does not call them.

`lean_python_closure_pipeline.py` provides `emit_normalized_obligations`, `ingest_lean_outcomes`, `evaluate_no_bloat_theorem_gate` and `evaluate_closure_promotion_gate`. Intake rejects a bare boolean, checks the installed Lean version against the repository pin, then builds the obligation's exact module with `lake build` and runs a failing negative control. These checks are diagnostic only: a module build does not verify required theorem statements or axioms, freshness of build artifacts, or correspondence with Python behavior. All closure promotion remains blocked until those obligations have independently verified evidence; a caller-supplied readiness label cannot bypass the block.

This receipt check covers the native Lean source attached to a repository obligation. It does not compile or authenticate fragments emitted by the separate webspace translator.

**The word "translation" in the repository subsystem refers to auditing whether a named unit's Python and Lean agree — not to lowering arbitrary source.** There is no source-to-source compiler in `src/core/`.

---

## 2. The shape: one hub, not a matrix

Nine languages are supported. None translate to each other directly. Every route is:

```
source ──► IR ──► Python ──► re-parse ──► Lean
```

Python is the hub because its syntax is the closest of the supported languages to a readable IR, which keeps the intermediate text legible enough for a person to check by eye before trusting the Lean. Python↔Lean also runs directly.

This is why adding a language means one front end and one back end rather than a pair of translators per existing language: nine languages would otherwise be thirty-six code paths.

---

## 3. The staging, and why the re-parse is the checkpoint

A non-Python source is lowered to the IR, emitted as Python, **parsed again from that Python text**, and only then emitted as Lean.

The re-parse is the load-bearing part, not ceremony. It means a bug in a front end surfaces as Python that will not parse — a loud, located failure — rather than as Lean that looks plausible. A translator that goes straight from IR to target has no such checkpoint, and its errors are silent.

`pipeline.js` exports:

| Export | Line | Role |
|---|---|---|
| `LANGUAGES` | 28 | The nine front and back ends |
| `LANGUAGE_LIST` | 103 | Ordered list |
| `collectNotes` | 113 | Which semantic caveats this translation actually triggers |
| `translate` | 176 | One-direction translation |
| `roundTrip` | 268 | Out and back, compared node for node |
| `coverageLine` | 297 | One-line coverage summary |

`roundTrip` returns `ok` by comparing the outgoing IR against the IR recovered after the full loop, and states its own ceiling in the returned note: *not a claim that the Lean elaborates or that any theorem holds.*

---

## 4. The IR

The intermediate representation is deliberately small. Its type table (`ir.js:20`) is:

| IR type | Note |
|---|---|
| `Int` | Unbounded; every fixed-width source integer widens to it |
| `Nat` | Non-negative; the only refinement bound the IR carries |
| `Bool` | |
| `Float` | |
| `String` | |
| `Unit` | |
| `Unknown` | Where the source did not say |
| `List<T>` | The only container |

What the IR **cannot** carry is what forces most of the refusals: refinement types beyond non-negativity, sum types, record types, addresses, ownership or borrowing, iteration protocols, and concurrency. Each of those absences is reported at the stage that meets it rather than at the front door.

A gap is `{ line, construct, reason }`. Gaps are values, not exceptions: a translation returns its output and its refusals together, so a caller cannot receive a program without also receiving the list of what was left out.

Brace and parenthesis scanning lives in `scan.js` and is shared by the brace-structured front ends. A mismatched brace yields a *shorter* program that parses cleanly, so two copies of that scanner would be two places for the same silent bug.

---

## 5. The nine front ends

### 5.1 Matrix

| Language | Lines | Why it is in the pipeline | Primary refusals |
|---|---:|---|---|
| Python | 391 | The hub | classes, decorators, comprehensions, exceptions, generators, `match`, imports, default arguments, method receivers |
| Lean 4 | 516 | Target and source | tactic proofs, declarations without `:=` bodies, branch-local rebinding, `while` |
| JavaScript | 280 | Proves the hub is real | `class`, `switch`, `try`, `for`, generators, destructuring, `async` |
| TypeScript | 176 | A control, not coverage | unions, intersections |
| Rust | 511 | Expression-oriented like Lean | ownership, borrowing, lifetimes, traits, `match`, `?`, `struct`/`enum` |
| C++ | 440 | The opposite of Rust | preprocessor, classes, templates, `for`, `switch`, `goto`, `do`, exceptions, pointers, references |
| Go | 626 | Smallest grammar here | three-clause `for`, `range`, goroutines, channels, `select`, `defer`, multiple returns, `(T, error)` |
| Haskell | 497 | Tests purity of evaluation | application by juxtaposition, `!!`, rebinding, loops |
| Ada | 698 | Here for its types | refinement ranges beyond non-negativity, `rem`, integer `/`, unresolved calls |

### 5.2 Python — the hub

Supported: `def` with annotations, `return`, typed and untyped assignment, augmented assignment, `if`/`elif`/`else`, `while`, and the expression grammar in `expr.js`.

Refused: classes, decorators, comprehensions, exceptions, generators, `match`, imports, default arguments, method receivers.

Default arguments are refused for a specific reason rather than as a blanket exclusion: Lean has no default arguments, so the translation would have to choose an application order, and it declines rather than guesses. A method receiver is refused because it only means something inside a class, which is itself outside the subset.

### 5.3 Lean 4 — the target and a source

The two directions are **not symmetric**, and pretending otherwise is the main way a tool of this kind lies.

- **Python → Lean.** A function becomes a `def` with a `let` chain: pure, total, checkable.
- **Lean → Python.** A `def` is a computation and translates. A `theorem` is a proof obligation and does not. Only the theorem's **statement** becomes a runnable predicate, and the emitted code says in the output that a predicate returning true is not a proof.

Sequential rebinding becomes shadowing `let`s (`let x := 0; let x := x + 1`), which is faithful because Lean permits shadowing. A binding made inside a branch and read after it is not faithful — it needs state threading — so it is a gap. A `while` loop needs a termination proof, which is mathematics rather than syntax, so it is a gap too. `by`-blocks are refused as proofs.

### 5.4 JavaScript — proof that the hub is real

If the pipeline only handled Python and Lean, the claim that any language reaches Lean through Python would be an architecture diagram rather than a fact. With a third front end the path is exercised end to end, and a bug in the JavaScript front end surfaces as Python that does not parse.

### 5.5 TypeScript — a controlled comparison

TypeScript is JavaScript with exactly one bit added: annotations. It **shares `javascript.js`'s statement parser on purpose**, so exactly one variable changes.

That settles an ambiguity the pipeline could not otherwise resolve. JavaScript→Rust refuses; until TypeScript existed, it was impossible to say whether the refusal was a fact about JavaScript or a fact about the Rust back end. Because TypeScript adds only annotations, the cause can be isolated.

It also demonstrates a real type divergence: `number` is an IEEE-754 double, so `add(a: number, b: number)` becomes `f64` where the same function from Python is `i64`. A union such as `number | null` is a sum type the IR does not have, so it is refused and named rather than flattened to its first member.

### 5.6 Rust — expression-oriented, like Lean

Rust earns its place for a reason specific to it: a Rust function body is a block whose last expression is its value, which is the shape the Lean back end must build by hand out of a statement list. So the Rust back end emits `{ a }` where the Lean back end emits `a`, and the Rust front end reads a trailing expression as a return.

What is refused matters more here than elsewhere. Rust's interesting features have no counterpart in the IR: ownership, borrowing, lifetimes, traits, `match`, `?`. None is approximated. A shared reference is refused rather than flattened to a copy, because flattening silently discards the aliasing the source relied on. A mutable borrow is refused outright, because it is a claim about who may write and the IR cannot carry that claim.

`while` **is** translated in Rust but not in Lean. That is not an inconsistency: Rust has a while loop and Lean does not, so each stage reports the gap that is genuinely its own. A refusal belongs at the stage that cannot express the construct.

`let mut` is preserved. A name assigned anywhere in the body is emitted with `mut`, because emitting `x = x + 1;` against a plain `let` is Rust that does not compile — and a translator whose output fails to compile has told the reader nothing except that it did not check.

### 5.7 C++ — the opposite of Rust, in the way that matters

C++ is statement-oriented, so the same IR emits a trailing expression in Rust and a `return` statement here. A pipeline that only translated between languages sharing a shape would never find out whether it was reading structure or copying surface.

Preprocessor directives are blanked and reported as **one** gap rather than one per line, deliberately: a real C++ file opens with several includes, and a coverage report that leads with four lines about headers teaches a reader to skip the report.

`++` and `--` are translated, as an assignment of one more or one less, because they are ordinary in the subset and unambiguous on a plain integer.

The honesty problem with C++ is larger than with Rust, and it is stated rather than buried: signed integer overflow in C++ is **undefined behaviour** — not wrapping, not an error, but a condition the compiler is entitled to assume never happens. Lean's `Int` and Python's `int` are unbounded and well defined, so a C++ program that overflows has no answer to be faithful to, and the translated one does.

### 5.8 Go — looks like C++, shares almost nothing

The same IR that C++ renders as `while (x) { }` renders here as `for x { }`; the declaration C++ writes `int x = 1;` is written `x := 1`; the semicolon does not exist. If the pipeline were copying surface, adding Go would mean a second translator. It means one front end and one back end.

Go's genuine advantage is that the grammar is small: no operator overloading, no implicit conversion, no preprocessor, no macros, and exactly one loop keyword.

Refusals, each specific:

- **Three-clause `for`** has an initialiser and a post statement, and the IR has neither. It is refused rather than unrolled into a `while` with a synthetic prelude, because that prelude would be a scope the source never declared.
- **`for range`** iterates a container; the IR has a list type but no iteration protocol.
- **Goroutines, channels, `select`, `defer`** are Go's actual subject matter and none is a computation the IR can express. A `go` statement launched from translated code would be a concurrency claim the pipeline cannot check.
- **Multiple returns, and `(T, error)` in particular** are refused because an `error` is an interface with a method and the IR has no sum type. Flattening to the first value would silently discard the failure the source was built to report.
- **Pointers and variadic parameters**, for the same reason C++ refuses them.

Floor division is refused in the **back end**, not the front end: Go's `/` truncates toward zero and the language has no flooring operator, so emitting `/` for a Python `//` would compile and give a different answer for negative operands.

### 5.9 Haskell — the only other pure language

Every other target here has statements. Lean is pure too, but Lean is a proof assistant first, so its presence tests whether a program can be **stated**. Haskell tests whether the same program can be **evaluated** under the same restriction.

So the IR is collapsed, not transcribed:

```
[let y = e1, return e2]                  →  let y = e1 in e2
[if c then [return a] else [return b]]   →  if c then a else b
[return e]                               →  e
```

Anything that cannot be collapsed is refused: a rebinding is a different program in a pure language rather than a rendering of this one, and a loop needs recursion plus a termination argument. This is the same boundary the Lean back end draws, reached independently — and two back ends arriving at the same refusal from different directions is evidence about the IR rather than about either back end.

The application boundary is stated plainly: Haskell applies functions by juxtaposition (`f a b`) and indexes with `!!`, and neither form is in the expression grammar the pipeline shares. Emitting them would produce text the pipeline could not read back, and a translator that cannot re-read its own output has no way to check itself. Function application, field access and indexing are therefore refused per function. It is a narrow subset — but the subset the round-trip check can actually stand behind.

What travels exactly: Haskell's `div` and `mod` floor toward negative infinity and take the sign of the divisor, which is Python's reading of division. On this one point Haskell and Python agree and C++ and Go do not.

### 5.10 Ada — here for its types

Every other language in this pipeline is present because its **syntax** differs. Ada is present because its **types** differ.

An Ada subtype carries a predicate. `subtype Percentage is Integer range 0 .. 100` is not a synonym for Integer; it is a distinct type a compiler checks, and a value outside the range is a `Constraint_Error` rather than a comment. That is the one thing Lean has (`Fin n`, `Nat`) that the IR cannot express at all — making Ada the only language in reach where both ends of the pipeline can state a bound the middle cannot carry.

`Natural` and `Positive` are constrained subtypes whose constraint is non-negativity — exactly what the IR's `Nat` means — so that bound crosses, and crosses in one direction only: Ada's range is bounded and Lean's `Nat` is not, so widening is safe and the return journey is a narrowing the back end states where it emits. Every other range is a predicate with no home in the IR and is recorded as a gap at the declaration, because a type that says `0 .. 100` and a type that says nothing are not the same type.

Ada divides four ways and the IR has two: `/` truncates toward zero, `rem` takes the sign of the dividend, `mod` takes the sign of the divisor, `**` is exponentiation. Only `mod` maps exactly onto the IR's `%`. `rem` is refused, and an integer `/` is refused rather than emitted as Python `//`, which floors and therefore disagrees on every negative operand.

One ambiguity Ada does not resolve: a function call and an array index are the same syntax, `F (X)`, and only the declarations say which. This front end carries functions and values, not declarations, so a `Name (...)` it cannot resolve within the module is reported unresolved rather than guessed to be a call. Guessing would emit a call where the source indexed.

---

## 6. The divergence register

Sixteen `SEMANTIC_NOTES` (`ir.js:423`) record the places where the languages genuinely disagree. They are attached only where they apply — `collectNotes` walks the translated IR, so a translation carries its own caveats rather than a blanket list that teaches a reader to skip it.

| Note | What diverges |
|---|---|
| `floorDiv` | Python `//` floors toward negative infinity; Lean `Int.ediv` is Euclidean and `Nat` division truncates |
| `modulo` | Python `%` takes the sign of the divisor; Lean `Int.emod` is always non-negative |
| `realDivision` | Python `/` is true division (`5/2 = 2.5`); every other language here divides integers as integers, so the emitted `/` truncates — and where the declared result is a float it fails to type-check rather than merely truncating |
| `integerWidth` | JavaScript numbers are doubles; exactness above 2^53 is lost and no translator can prevent it |
| `rustWidth` | Rust integers are fixed-width and wrap or panic; the signed/unsigned distinction is dropped, so every Rust integer becomes `Int`, which admits values the original could not hold |
| `cppOverflow` | Signed overflow in C++ is undefined behaviour, and the width of `int` is implementation-defined |
| `goIntegers` | Go's `int` is 32 or 64 bits by platform and overflow wraps silently |
| `haskellPurity` | Laziness: a term the source evaluated eagerly may here not be evaluated at all, so a program that would raise or diverge can terminate quietly |
| `mutation` | Sequential rebinding is faithful as shadowing `let`s; branch-local rebinding read afterwards is not |
| `loop` | Lean has no unbounded `while`; translating one requires a termination proof |
| `listIndex` | Python raises `IndexError`; Lean's `xs[i]!` is total and returns a default, so the translated program does not raise where the original did |
| `proof` | A theorem is a proof obligation, not a computation; only its statement is translated |
| `typescriptNumber` | TypeScript has one numeric type and it is a double, so `number` is read as `Float` |
| `adaRanges` | An Ada subtype's predicate is dropped at the boundary; `Nat` carries non-negativity, and then widens to `Int` at the Python hub because Python has one integer type |
| `adaDivision` | Ada's four division-adjacent operators map onto two; only `mod` is exact |
| `adaCallAmbiguity` | `F (X)` is both a call and an index, resolvable only from declarations this front end does not carry |

Two of these are worth naming outside the table because they are the ones most easily mistaken for rounding:

- **C++ overflow** is a stronger divergence than Rust's. Rust overflow at least has a specified result; C++ overflow has no answer to be faithful to.
- **List indexing** is a behavioural difference, not a formatting one: the translated program does not raise where the original did.

---

## 7. What is checked

Three instruments, of different strength.

### 7.1 The self-test suite — 51 cases

`selftest.js` (545 lines) runs four kinds of check:

| Kind | Count | What it asserts |
|---|---:|---|
| `translated` | 19 | A named source produces output containing specified needles |
| `refused` | 17 | A named construct is refused rather than dropped |
| `roundTrips` | 9 | Structure survives the full loop |
| `kernel` / `kernelText` | 6 | The second kernel accepts or rejects a fragment as expected |

The refusal cases matter as much as the translation cases. A translator is only honest if what it declines is enumerated, so 17 of the 51 cases exist to prove that a construct is refused rather than silently dropped.

### 7.2 The second kernel

`src/lib/lean4/kernel/` (606 lines across `lex`, `parse`, `types`, `elaborate`, `index`) is an independently written reader and type checker for the fragment the pipeline emits. It shares no tokenizer, parser or type table with the translator, because agreement between two copies of one implementation proves nothing.

`checkLeanFragment` returns `{ ok, checked, findings, line }` where `ok` is **three-valued**:

- `true` — declarations were read and no disagreement was found
- `false` — a disagreement between the emitted fragment and the types its own signatures declare
- `null` — nothing was judged, because no `def` was emitted

The third state is deliberate. Collapsing it into `true` would let "agrees" be reported for a fragment the kernel never read a declaration from.

Its header states its ceiling: it does not mean Lean accepts the fragment, does not elaborate to Lean's kernel, does not check a proof, and does not decide whether a translated theorem statement is true. Its value is that it **can disagree**, and a disagreement is a fact about the emitted text rather than an opinion about the emitter.

### 7.3 The real-Lean lane — one file

`public/lean-verify.cjs` (206 lines) is the only instrument here that invokes Lean itself. It checks three different things:

1. `lean/VerdictLattice.lean` (93 lines) compiles — the theorems are proved, not asserted.
2. The operation the app uses **is** the operation that was proved: Lean emits its truth table for `worst`, and that table is compared against one computed by running the app's own join from `public/verdict-lattice.cjs`. A proof about a Lean function says nothing about a JavaScript one until the two are shown to be the same function.
3. The compiler **rejects** a false theorem. A checker that cannot fail is worse than no checker, so the negative control is part of the evidence and is recorded in the receipt beside the result it qualifies.

It locates Lean via `$LEAN_BIN`, then `lean` on PATH, then `./.lean/bin/lean`. With none of those it exits **2** and writes **no receipt** — an absent toolchain is reported, never worked around. That exit code is what lets a maintain gate distinguish "not verified here" from "verified and failed."

It is bound to a single file: line 37 sets `const SRC = path.join(ROOT, 'lean', 'VerdictLattice.lean')`. A fragment produced by the translator cannot enter it without editing the file. That is the gap in section 9.

---

## 8. What this establishes, and what it does not

**Established.**

- A program in the supported subset survives from its source language to Lean with its structure intact, and that survival is checked by comparison of the IR before and after.
- Every construct outside the subset is refused with a line number and a reason. Refusals are returned as data alongside the output, not raised as exceptions.
- Sixteen named semantic divergences travel with the translations that trigger them.
- The emitted fragment is type-checked by an independently written kernel that can and does disagree with the emitter.
- `lean/VerdictLattice.lean` compiles, its truth table matches the app's join, and the compiler rejects a deliberately false theorem.

**Not established.**

- That any translated fragment elaborates in Lean. No translated fragment has been given to Lean.
- That any theorem holds. A translated theorem is a **statement**; its proof was not translated.
- That the second kernel's acceptance implies Lean's. They are different instruments with different rules.
- That the divergence register is complete. It records the divergences the authors found, which is not the same as all of them.

The pipeline therefore can claim structural fidelity and cannot claim proof. That distinction is the whole reason the second kernel is written separately and the reason `roundTrip` states its own ceiling in its return value rather than in a comment.

---

## 9. The open gap

No fragment emitted by `src/lib/lean4/pipeline.js` is ever compiled by Lean. Its only judge is the second kernel, which by its own words cannot say Lean accepts it. The repository's `ingest_lean_outcomes` now rejects a boolean-only verdict and independently builds the exact native obligation module with the pinned Lean toolchain, after checking the source hash and running a negative control. This does not connect the webspace translator to the repository verifier.

**The remaining hazard.** `checkLeanFragment(...).ok === true` is not compiler evidence and cannot pass the repository receipt gate. No row is promoted merely because translator-side checks or caller-supplied metadata say it passed. Closing the remaining webspace-to-repository gap incorrectly is worse than leaving it open, because the result would be a promotion receipt that looks earned.

**The join also needs keys the translator does not have.** `ingest_lean_outcomes` and `evaluate_closure_promotion_gate` expect `unit_id`, `result_class` and `returned_certificate_types`. pillar1099's `_result_class_for_proof_class` fixes the vocabulary: `LEAN_UNCONDITIONAL` → `UNCONDITIONAL_THEOREM`, `LEAN_CONDITIONAL_WITH_NAMED_AXIOMS` → `CONDITIONAL_THEOREM`, else `EXECUTABLE_AUDIT`. A `translate()` result carries none of these, so even a correct verdict currently has nowhere to be filed.

**A constraint worth stating before this is built.** `lean/VerdictLattice.lean` has no `import` lines, which is why it compiles standalone. Compiling a translated fragment against `lean4/` pulls in mathlib at `v4.22.0-rc2` and a full build. The honest split is a standalone fragment check first — no mathlib, fast, usable in CI as the current verifier is — and project integration as a separate, heavier lane that states its own cost. The fast lane must not be allowed to imply the heavy one.

Filed as **#1388**. The boolean-only intake guard is implemented. Remaining integration work is to parameterise the webspace verifier, retain two explicitly labelled verdicts, and map a compiled fragment to `unit_id`/`result_class` without treating translator-side checks as compiler evidence.

---

## 10. Reproducing the claims in this document

The translator and the second kernel are browser-side and spend no credits:

```js
import { runSelfTests } from '@/lib/lean4/selftest.js';
import { translate, roundTrip } from '@/lib/lean4/pipeline.js';
import { checkLeanFragment } from '@/lib/lean4/kernel/index.js';

runSelfTests();                                   // the 51 cases
translate({ source, from: 'rust', to: 'lean' });  // one direction
roundTrip({ source, from: 'python' });            // out and back, compared
checkLeanFragment(emitted);                       // the second kernel's tri-state
```

The real-Lean lane requires a Lean toolchain:

```bash
node public/lean-verify.cjs      # exit 0 verified · 1 failed · 2 no toolchain
```

Exit 2 is not a failure of the code under test. It means no Lean was found, and no receipt is written.

Every count in this document was read from the source. The line numbers are given so a reader can check them rather than trust them.

---

## Appendix A — file inventory

| File | Lines | Role |
|---|---:|---|
| `src/lib/lean4/expr.js` | 358 | Shared expression tokenizer and grammar |
| `src/lib/lean4/ir.js` | 527 | Types, gaps, semantic notes, IR walkers |
| `src/lib/lean4/scan.js` | 144 | Brace/paren/bracket scanning, shared by brace-structured front ends |
| `src/lib/lean4/python.js` | 391 | Hub front end and back end |
| `src/lib/lean4/lean.js` | 516 | Lean 4 front end and back end |
| `src/lib/lean4/javascript.js` | 280 | JavaScript |
| `src/lib/lean4/typescript.js` | 176 | TypeScript (control) |
| `src/lib/lean4/rust.js` | 511 | Rust |
| `src/lib/lean4/cpp.js` | 440 | C++ |
| `src/lib/lean4/go.js` | 626 | Go |
| `src/lib/lean4/haskell.js` | 497 | Haskell |
| `src/lib/lean4/ada.js` | 698 | Ada |
| `src/lib/lean4/pipeline.js` | 304 | Staging, translate, roundTrip, collectNotes |
| `src/lib/lean4/selftest.js` | 545 | 51 self-tests |
| `src/lib/lean4/kernel/*` | 606 | Second kernel (5 files) |
| `public/lean-verify.cjs` | 206 | The real-Lean lane |
| `lean/VerdictLattice.lean` | 93 | The one file the real-Lean lane verifies |
| **Translator total** | **6,619** | Excluding the verifier and the Lean file |

---

## Appendix B — the repository side, for contrast

| Item | Value |
|---|---|
| Lean build | `lean4/lakefile.lean`, package `unitary-manifold` |
| Toolchain | `leanprover/lean4:v4.22.0-rc2` |
| Dependency | `mathlib4 @ v4.22.0-rc2` |
| Lean sources | 161 `.lean` files under `lean4/UnitaryManifold/` |
| CI | `.github/workflows/lean4-check.yml`, `kernel-ci.yml` |
| Bridge contract | `src/core/lean_python_bridge_ir.py` (265 lines) |
| Closure pipeline | `src/core/lean_python_closure_pipeline.py` (162 lines) |
| Verdict intake | Local pinned-toolchain module build plus negative control; see `src/core/lean_python_closure_pipeline.py` |

The repository compiles its own Lean. The webspace translates into Lean. Nothing yet carries a translated fragment from the second to the first.

---

*This document describes engineering, not physics. It makes no claim about the Unitary Manifold's scientific content and none about the truth of any translated theorem statement. Where it says something is established, section 7 names the instrument that establishes it and section 8 names the boundary of that instrument's authority.*
