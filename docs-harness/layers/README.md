# Layer-Based Model-Specific Add-On Prompts

Bale and workers follow the same selection rules at [session start](../INDEX.md#session-retrieval).

## Structure

```text
docs-harness/layers/
└── layer-<N>/
    └── agents/
        ├── <exact-model-identifier>.md   (loads only for that exact model)
        ├── <exact-model-identifier-2>.md
        └── reasons-and-purposes.md       (rationale log; never auto-loaded)
```

- `layer-<N>` folders are stages applied in ascending order. Add a new layer
  only for a separately ordered stage; otherwise add files to an existing
  layer's `agents/` folder.
- `agents/` is flat: every model's file sits directly in it, with no
  per-provider subfolder (User decision 2026-09-26).
- A layer may also contain hooks. Its `hooks/README.md` owns their scope and activation.

## Model-specific file matching

Match the filename under `agents/` to the runtime's exact model and
effort in kebab-case, e.g. `gemini-3.8-flash-high.md`. Use the model ID
alone when effort is unavailable. Exclude `README.md` and
`reasons-and-purposes.md`. On an exact match, the first checkbox under
`## Activation` controls loading. Files without a checkbox stay enabled.
Only the User changes these switches.

There is no family-wide tier that loads for every model of one provider
(User decision 2026-09-26); do not add one. Platform-wide instructions live
outside `layers/`, in [claude-instructions/](../claude-instructions/README.md)
and [agy-instructions/](../agy-instructions/README.md).

## Loading procedure

At INDEX step 4, follow the session read list. Resolve the model and
effort from the runtime without asking the User. Without the list, walk
layers in numeric order. In each layer, select the enabled exact add-on,
then check hook scope and activation per `hooks/README.md`. With an unknown
model, skip add-ons and continue with hooks. Mention the gap only if it
affects the task.

Announce each selected add-on's path before loading it. Apply layers
cumulatively for the session and report conflicts. Repeat on a workspace
switch or loss of routing context.

## Adding a model-specific add-on prompt

1. Determine the identifier the runtime actually resolves for the target model
   (model ID plus effective Effort, kebab-case, or the model ID alone when no
   effort is exposed); confirm it natively rather than guessing a suffix.
2. Create `docs-harness/layers/<layer>/agents/<identifier>.md` directly under
   that `agents/` folder.
3. Add an `## Activation` section with one enable checkbox. Optionally
   record the reason in the layer's `agents/reasons-and-purposes.md`.
   Never name a supporting file after a resolvable model identifier.
