# actchain-demo

A deliberately simple playground repo for testing [ActChain](https://github.com/iggypopi/ActChain) —
the GitHub Actions supply-chain scanner.

## What's in here

| File | Purpose |
|---|---|
| `.github/workflows/ci.yml` | Active CI: unpinned `actions/*` tags **plus one already-SHA-pinned action** (ActChain should pin the former, skip the latter) |
| `.github/workflows/release.yml` | Manual-only: a third-party action (`softprops/action-gh-release`) |
| `.github/workflows/security.yml` | Manual-only: subpath action refs (`github/codeql-action/init@v3`) |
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

See the ActChain README for `--ai`, exit codes, and everything else.
