# .claude/implement.md
# Per-repo settings for the /implement skill. Every key is optional.

tracker: linear
default_team: ENG
base_branch: develop

check_commands:
  install: pnpm install
  build: pnpm build
  test: pnpm test --filter <changed-package>
  typecheck: pnpm typecheck
  lint: pnpm lint
  format: pnpm format:check

run_command: pnpm dev
ui_url: http://localhost:5173

review_policy: .github/review-policy.md

# Leave out to use the built-in rubric.
risk_score_command: node tools/risk-score.mjs --base origin/develop --head HEAD
risk_limit: 15

screenshot_gate: true

# Leave out to skip the static-analysis step.
static_analysis_check: SonarCloud Code Analysis
