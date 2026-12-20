# Lauren Tan (@poteto) on software factories and agent verification

Read 2026-12-20 for Base Harness 2.1.0 (`c5ce828`). Main sources are the [X post](https://x.com/poteto/status/2130046873268334977), its [public mirror](https://teapawt.org/poteto/status/2130046873268334977) and the [AI Engineer transcript](https://ai.engineer/code/2026/talks/lauren-tan).

## 1. Which post matches the Facebook preview?

### Takeaway

The best match is Lauren Tan's [closing post](https://x.com/poteto/status/2130046873268334977) on December 7, 2026 at 21:08 UTC. That was December 8 at 04:08 in Vietnam. The match is strong but indirect.

### Cited Findings

- The [Facebook preview](https://www.facebook.com/share/p/1MMh4jbChJ/) describes a final comment on a debate. Lauren finds the term too vague and turns to specific techniques.
- [X's public oEmbed response](https://publish.twitter.com/oembed?url=https%3A%2F%2Fx.com%2Fpoteto%2Fstatus%2F2130046873268334977&omit_script=true&dnt=true) confirms the author, handle, permalink, date and opening. The [indexed mirror](https://teapawt.org/poteto/status/2130046873268334977) shows the time and the [linked talk](https://www.youtube.com/watch?v=O_zcc6Xl12g). The [Hot Toast copy](https://allahabadi.dev/hot-toast/2026-12-09/skip-software-factory-use-checks-you-own/) points back to the same post and includes all seven sections.
- An [earlier response on December 7](https://x.com/poteto/status/2130043464859476063) also criticizes the label. A [December 8 reply](https://x.com/poteto/status/2130306877506679129) describes scheduled and event-driven automation. Both openings were checked through X oEmbed.

### Inferences

- The closing language and the switch to practical techniques jointly identify the most likely post. The phrase about finality distinguishes it from the earlier response.

### Gaps

- Facebook returned a truncated description. X's main page was inaccessible to the web reader. The public embed confirms only the beginning of the long post. Direct access to the indexed mirror later returned HTTP 530. Use the Hot Toast copy if the mirror is unavailable. A link from the full Facebook post would settle the attribution.

## 2. What does Tan want engineers to change?

### Takeaway

Make the supported implementation easy to choose. Let the agent get executable feedback, correct its work and show the result before increasing automation.

### Cited Findings

- The [December 7 post](https://teapawt.org/poteto/status/2130046873268334977) covers seven areas. Design can rule out bad states. Static checks can reject invalid dependencies. Tests can explore behavior or compare implementations. Formal tools can check specified properties. Runtime signals can reveal failures. Fast reproducible checks make feedback useful. Evaluate any remaining instructions that depend on judgment.
- In the [November 11 talk](https://ai.engineer/code/2026/talks/lauren-tan), Tan describes restricting imports across Electron processes. A map connects user-facing feature names to tools that operate the app. Reviewers can inspect recordings and state diagrams. The [standalone recording](https://www.youtube.com/watch?v=O_zcc6Xl12g&t=580s) covers verification from 09:40.
- In [a reply on December 7](https://x.com/poteto/status/2130051332526489634), Tan reports finding notification bugs with formal work and difficulty keeping specifications aligned with code. She [adds state machines](https://x.com/poteto/status/2130052859177881847). On [December 8](https://x.com/poteto/status/2130101150418346219), she supports shared checks alongside different personal workflows.
- In the [December discussion with Matt Palmer](https://www.youtube.com/watch?v=7_kbBlaCQ9k), the speakers discuss verifying changes before adding triggers. The [third-party transcript](https://dubspeak.com/software-factories-lauren-tan-20261211/) at 44:46–44:59 recommends repeating evaluations when changing models.

### Inferences

- A ticket can connect a user action to a command, expected result and inspectable artifact. A model can identify a sequence worth replaying against the implementation. The list offers options for different risks.

### Gaps

- The discussion was checked through published video metadata and transcript excerpts. No direct video playback or production-system access was used.

## 3. What remains a judgment call?

### Takeaway

Tan gives a case study. Its metrics cannot establish a general improvement in quality or token cost.

### Cited Findings

- At the [November 11 talk](https://ai.engineer/code/2026/talks/lauren-tan), Tan reported about 11,000 team pull requests shipped the previous month and a relative revert rate near 0.5%. The organizer labels these self-reported outcomes.
- In their [December 7 exchange](https://x.com/poteto/status/2130075631274623336), Tan expects some instructions to lose value as models improve. [Itamar Friedman](https://x.com/itamar_mar/status/2130083147631001998) distinguishes model workarounds, independent verification and organizational authority.

### Inferences

- Retest workarounds when models change. Preserve user authority and explicit decisions on ambiguous requirements. Compare local outcomes on matched tasks and count rework and verification costs.

### Gaps

- The sources provide no independent audit of the team's changes, escaped defects or token savings. Revert rate alone misses defects corrected in later patches.
