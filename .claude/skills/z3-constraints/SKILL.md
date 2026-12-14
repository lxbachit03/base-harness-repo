---
name: z3-constraints
description: Use Z3 to check a permission scenario, find conflicting Harness constraints, try a proposed rule change, or compare a modeled decision with agent behavior.
---

# Z3 Constraints

## Guide the user

For `$z3-constraints` alone, ask just this question in the user's language.
Use the host's question tool when available. Otherwise ask in chat.

> Bạn muốn kiểm tra điều gì?
>
> 1. Xem một hành động có được phép trong tình huống cụ thể hay không.
> 2. Tìm xung đột giữa các quy tắc đã mô hình hóa.
> 3. Thử thêm hoặc sửa một quy tắc.
> 4. Đối chiếu kết quả Z3 với hành vi của agent.

Wait for the answer. Accept numbers, short phrases and combined choices.
Ask one missing decision at a time. Offer numbered examples for an unclear
scenario, such as writing unit tests after a fix request, editing during
review or delegating from a worker. For a draft, accept a sentence or file
and propose the conditions yourself. Reuse previous answers. Handle a
complete request directly and answer usage questions without running tools.

## Check the selected case

Read the [model and run guide](references/checking.md) before solving.
Resolve paths from this skill. Read the applicable source rules, identify
the same actor, action, target and task, and state any assumptions that
change the answer. Use TLA+ for claims about the order of events.

- **Scenario.** Set the known facts. If multiple outcomes remain possible,
  name the missing fact that changes the answer. Ask only if it matters.
- **Conflict scan.** Run the whole modeled set. Report the coverage and
  any pair that can both grant and deny the same action.
- **Proposed change.** Run the baseline, isolate the draft, then repeat the
  baseline. Show a new witness or a changed decision. Keep real rules intact.
- **Agent comparison.** Use supplied observations. If the choice is open,
  offer existing logs or an authorized trial on disposable inputs. Compare
  the action actually taken with the same modeled facts. Separate a stated
  intention from a file change. A menu selection grants no action or delegation.

Explain the decision in the user's language with the source IDs, decisive
facts, evidence and limits. For conflicts propose a narrower rule and check
it separately. Treat missing coverage and failed checks as unresolved.
The model never grants permission to perform the action.
