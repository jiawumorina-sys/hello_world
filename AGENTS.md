# Project instructions

- Keep changes small and scoped to the request.
- Follow existing conventions.
- Report checks actually performed.

## Development workflow

- For new features or unclear requirements, use `brainstorming` to clarify scope and acceptance criteria before implementation.
- For multi-step work, use `writing-plans` to create a plan and `executing-plans` to follow it.
- For features and bug fixes, use `test-driven-development` to observe a failing test before implementing the minimum change. Refactor with tests passing.
- Apply `coding-standards` throughout design, implementation, and review.
- Use `verification-before-completion` to run the relevant checks and report failures as well as passes.
- Before delivery, use `requesting-code-review` for an independent reviewer agent when available. Provide the requirements, diff, and verification results. Address findings with tests and rerun checks. If an independent agent is unavailable, report that limitation.

## Specialist skills

- For significant architecture changes, consult `architecture-patterns` and record decisions with `architecture-decision-records`.
- For frontend work, select the applicable frontend or Vercel skill from `.agents/skills/`.
- For multi-file refactoring, use `refactor-plan` before changes and `review-and-refactor` when reviewing the result.
