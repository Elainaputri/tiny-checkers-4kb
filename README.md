# Tiny checkers engine

A deterministic Python engine for the Tiny Checkers gauntlet. `main.py` is self-contained and sends sequential POST requests to `MAKEFUN_ENV_URL`. It uses bounded iterative-deepening negamax with alpha-beta pruning and evaluates men, kings, advancement, and piece-square position.

Local validation requires the official kit and Docker. From the kit directory, run `node cli/makefun.mjs grade-local --kit . --bot /tmp/opencode/tiny-checkers-01/work --driver docker`.
