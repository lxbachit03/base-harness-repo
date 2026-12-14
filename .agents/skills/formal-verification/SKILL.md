---
name: formal-verification
description: Choose and combine TLA+, Z3, Lean and Rocq checks, find registered models, check whether evidence is stale, or reconcile models with observed behavior.
---

# Formal Verification

## Guide the user

For `$formal-verification` alone, ask only this question in the user's
language. Use the host's question tool when available, otherwise ask in chat.

> Bạn muốn kiểm chứng điều gì?
>
> 1. Kiểm tra một quyết định hoặc tìm quy tắc mâu thuẫn.
> 2. Tìm lỗi trong một quy trình hoặc chuỗi sự kiện.
> 3. Chứng minh hoặc bác bỏ một tính chất.
> 4. Kiểm tra thuật toán có đúng với đặc tả hay không.
> 5. Đối chiếu các mô hình với nhau hoặc với hành vi thực tế.
> 6. Kiểm chứng các thay đổi trong repo.
> 7. Để Agent chọn phương pháp từ mô tả của tôi.

Wait for the answer. Accept numbers, combined choices and free text.
Ask one missing decision at a time. Reuse the request, prior answers and
available sources. A rule ID, workflow name, file or short example can
suffice. With a complete request, skip the menu.

- **Missing target.** Offer numbered examples that fit the choice, such
  as #009 and #058, a worker regrant or a ticket transition. For 7, ask
  what could go wrong if the user has not described it yet.
- **Changes (6).** Inspect the named diff or revision. For current local
  changes include staged, unstaged and relevant untracked files. Map
  changed rules, transitions and algorithms to affected claims. If the
  range is unclear or empty, ask which change to check.
- **Ambiguous claim.** Propose a concrete failure and the expected result
  from the source. Ask only if competing interpretations change the verdict.
  For a comparison, reuse supplied observations. If necessary, offer
  existing logs or an authorized trial on disposable data.

## Check existing evidence

For a registry or freshness request, changes to modeled behavior, or
before relying on earlier results, consult the [registry](../../../docs-harness/formal-verification/README.md).
Run `python -I scripts/registry.py` from this skill, optionally with
`--model ID`. This checks the working tree. Match the requested revision
and claim before using a result. Check unregistered changes separately.

Use the reported registry directory. A consumer owns its root
`formal-verification/`. For authorized setup or migration follow
[consumer setup](../../../docs-harness/formal-verification/README.md#consumer-setup).
On missing or empty data report the coverage gap. Before relying on
another checkout, check the `formal-git` row of `harness-check --formal`.

For a Harness improvement or authorized ticket solution, reuse its
[before/after comparison](../../../docs-harness/formal-verification/README.md#compare-an-improvement)
if it covers the current files. Check the affected claims and prerequisites
against the requested outcome. Keep unrelated stale rows separate.
Return evidence to the existing improvement record or the ticket's
[Validation section](../../../docs-harness/tickets/README.md#formal-evidence-when-solving).

For a [Harness status report](../../../docs-harness/formal-verification/README.md#harness-status),
reuse the formal rows. Identify the check to rerun and its prerequisites.
Leave verification and repairs for a request that includes them.

For a status request, report the affected checks, reasons and next steps
and stop. For verification, rerun the affected procedures in dependency
order. A matching fingerprint only applies to the recorded verdict.
Do not refresh evidence as a side effect of checking it.

## Select by evidence

Honor explicit methods and limits. Choose the smallest set that answers
the request. Explain the choice briefly. For usage, recommendations or
planning alone, answer and stop before running checks.

| Question | Procedure to follow | Evidence |
| --- | --- | --- |
| Which conditions allow, deny or conflict at one instant? | [Z3 constraints](../z3-constraints/SKILL.md) | Satisfying facts or an excluded outcome under the encoded rules |
| Can a sequence reach a bad state, block valid work or miss progress? | [TLA+ workflows](../tla-workflows/SKILL.md) | TLC trace or bounded search with explicit properties and scheduling assumptions |
| Does a claim hold for all inputs or arbitrary finite histories? | [Lean proofs](../lean-proofs/SKILL.md) | Checked theorem or refutation with its hypotheses and axioms |
| Does an executable algorithm satisfy an independent specification? | [Rocq proofs](../rocq-proofs/SKILL.md) | Checked implications, with extraction and replay when needed |

For proofs, prefer the project's existing Lean or Coq/Rocq development.
For a documentation-only change without a formal claim, explain why
ordinary review suffices. Add a method only for a distinct obligation or
a requested cross-check.

## Run and report

For multiple methods, model comparison, runtime replay or the Permission
Epoch pilot, follow [coordination](references/coordination.md). Read only the selected
specialists' instructions and required guides. Pass each the complete
claim, inputs, scope and earlier answers. Continue at its working steps
without repeating its opening menu. Resolve its tools relative to that
skill. Run the selected checks when verification was requested.

Stay within [task authority](../../../docs-harness/harness-constraints/0822-user-authority-operation-gate.md).
A menu choice gives no permission to edit policy, dispatch workers, issue
real grants or install dependencies.

Report the answer in the user's language. For each claim give the method,
scope, evidence and limits. Interpret the result against the claim.
For example, a conflict-free rule set can still leave an action uncovered.
Distinguish a counterexample from a failed tool. For an unresolved claim
name the smallest check or input needed.
