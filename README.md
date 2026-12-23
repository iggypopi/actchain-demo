# actchain-demo

A deliberately simple playground repo for testing [ActChain](https://github.com/iggypopi/ActChain) —
the GitHub Actions supply-chain scanner.

## What's in here

| File | Purpose |
|---|---|
| `.github/workflows/ci.yml` | Active CI: unpinned `actions/*` tags **plus one already-SHA-pinned action** (ActChain should pin the former, skip the latter) |
| `.github/workflows/release.yml` | Manual-only: a third-party action (`softprops/action-gh-release`) |
| `.github/workflows/security.yml` | Manual-only: subpath action refs (`github/codeql-action/init@v3`) |
| `examples/full-showcase.yml` | **Inactive, inert** combination of the two showcases below: one scan shows the malicious-behaviour rules, the graph checks and zizmor together |
| `examples/supply-chain-risks.yml` | **Inactive** showcase of real supply-chain cases: a known-compromised action version, a floating tag named by a malware advisory, an impostor commit, a renamed repository, mutable references inside pinned actions |
| `examples/malicious-steps.yml` | **Inactive, inert** showcase of malicious CI techniques (runner memory dump, environment exfiltration, reverse shell, encoded payload, ...) for ActChain's built-in rules |
| `examples/risky-workflow.yml` | **Inactive** vulnerable workflow — copy it into `.github/workflows/` to watch ActChain's policy gate block the pinning PR |

## Quick start

```bash
# scan everything, PDF + JSON reports
actchain scan --repo iggypopi/actchain-demo --full

# preview the pinning PR without touching the repo
actchain scan --repo iggypopi/actchain-demo --full --create-pr --dry-run

# the real thing: scan, gate, open a pinning PR
actchain scan --repo iggypopi/actchain-demo --full --create-pr
```

```bash
# everything at once: rules, graph checks and zizmor in one scan (exit code 2)
actchain scan --repo iggypopi/actchain-demo --workflow-path examples/full-showcase.yml

# same, plus a custom OpenGrep rule (needs `pip install semgrep`; run from a clone of this repo)
actchain scan --repo iggypopi/actchain-demo --workflow-path examples/full-showcase.yml --opengrep-rules opengrep-rules
```

```bash
# the supply-chain showcase: expect a red "malicious" alert and exit code 2
actchain scan --repo iggypopi/actchain-demo --workflow-path examples/supply-chain-risks.yml
```

```bash
# the built-in rules showcase: every step is flagged, exit code 2
actchain scan --repo iggypopi/actchain-demo --workflow-path examples/malicious-steps.yml
```

See the ActChain README for `--ai`, exit codes, and everything else.
