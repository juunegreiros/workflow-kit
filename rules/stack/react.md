# React

1. **The library first.** Use the repo's component library and the styling conventions already in the code (tokens, spacing, class patterns). When the repo has none, use the profile's `ui_library`. The kit's default is `@toraline.tech/ui` with `@toraline.tech/tokens`. Token classes, never fixed colors. Pick tokens by meaning: `bg-page` for the page, `bg-primary` only for the main action. Text must stay readable on its background (4.5:1). Import `@toraline.tech/ui` only in `"use client"` files (`nextjs.md`, rule 8).
2. **Every screen with data** has a loading, an empty and an error state.
3. **Forms** use the repo's form library (for example react-hook-form with a schema resolver). With none, a small hook, unless the spec adds a library. Its rules come from the feature's zod schema. Errors show when the spec says; with no word in the spec, after the person leaves a field. Submit stays enabled: pressing it shows every error and focuses the first. A submit that waits disables the button and shows its loading state until it ends, so a second click does nothing.
4. **Accessible by default:** a real `button` for actions, a label for each field, headings in order, focus moves to what opened.
5. A component draws; a hook holds the behavior (`code-design.md`, R7). Presentation, UI state and server state stay apart (R13).
