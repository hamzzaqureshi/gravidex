#!/usr/bin/env bash
# Audit linked git worktrees before cleanup (read-only).
# Adapted from cursor/plugins@6e5454d (pstack/skills/poteto-mode/scripts/worktree-audit.sh, MIT).
# Usage: worktree-audit.sh [-b <base-ref>] [repo-path]
set -euo pipefail

base=""
while getopts "b:h" opt; do
    case "$opt" in
        b) base="$OPTARG" ;;
        h)
            printf 'usage: worktree-audit.sh [-b <base-ref>] [repo-path]\n'
            exit 0
            ;;
        *)
            printf 'usage: worktree-audit.sh [-b <base-ref>] [repo-path]\n' >&2
            exit 1
            ;;
    esac
done
shift $((OPTIND - 1))

repo="${1:-$(git rev-parse --show-toplevel 2>/dev/null || true)}"
if [ -z "$repo" ]; then
    printf 'error: not in a git repo; pass a repo path\n' >&2
    exit 1
fi
cd "$repo"
git rev-parse --git-dir >/dev/null 2>&1 || { printf 'error: not a git repo: %s\n' "$repo" >&2; exit 1; }

main_wt="$(git worktree list --porcelain | awk '/^worktree /{print substr($0, 10); exit}')"

if [ -z "$base" ]; then
    for cand in "$(git symbolic-ref --short refs/remotes/origin/HEAD 2>/dev/null || true)" origin/main origin/master main master HEAD; do
        if [ -n "$cand" ] && git rev-parse --verify --quiet "${cand}^{commit}" >/dev/null 2>&1; then
            base="$cand"
            break
        fi
    done
    if [ -z "$base" ]; then
        printf 'error: no base ref found; pass -b <ref>\n' >&2
        exit 1
    fi
fi

git rev-parse --verify --quiet "${base}^{commit}" >/dev/null 2>&1 || {
    printf 'error: base ref not found: %s\n' "$base" >&2
    exit 1
}

# Fetch PR state when both gh and jq are available; otherwise emit "-".
prs=""
if command -v gh >/dev/null 2>&1 && command -v jq >/dev/null 2>&1; then
    prs="$(mktemp)"
    trap 'rm -f "$prs"' EXIT
    if raw="$(gh pr list --author "@me" --state all --limit 200 --json number,state,headRefName 2>/dev/null)"; then
        printf '%s' "$raw" | jq '[.[] | {number, state: (.state | ascii_downcase), head: .headRefName}]' > "$prs" 2>/dev/null || printf '[]' > "$prs"
    else
        printf '[]' > "$prs"
    fi
fi

now="$(date +%s)"
printf '# base: %s\n' "$base"
printf 'SIZE\tAGE\tMERGED\tDIRTY\tREMOTE\tPR\tBUCKET\tWORKTREE\n'

rows="$(
    git worktree list --porcelain | awk '/^worktree /{print substr($0, 10)}' | while IFS= read -r wt; do
        [ "$wt" = "$main_wt" ] && continue

        size="$(du -sh "$wt" 2>/dev/null | awk '{print $1}')"
        [ -z "$size" ] && size="?"

        head="$(git -C "$wt" rev-parse HEAD 2>/dev/null || true)"
        head_ts="$(git -C "$wt" log -1 --format='%ct' HEAD 2>/dev/null || echo 0)"
        if [ "$head_ts" -gt 0 ] 2>/dev/null; then
            age="$(( (now - head_ts) / 86400 ))d"
        else
            age="?"
        fi

        if [ -n "$head" ] && git merge-base --is-ancestor "$head" "$base" 2>/dev/null; then
            merged="YES"
        else
            merged="no"
        fi

        porcelain="$(git -C "$wt" status --porcelain 2>/dev/null || true)"
        if [ -z "$porcelain" ]; then
            dirty="clean"
        elif printf '%s\n' "$porcelain" | grep -qv '^??'; then
            dirty="wip:$(printf '%s\n' "$porcelain" | grep -cv '^??')"
        else
            dirty="scratch:$(printf '%s\n' "$porcelain" | grep -c '^??')"
        fi

        branch="$(git -C "$wt" symbolic-ref --quiet --short HEAD 2>/dev/null || true)"
        if [ -z "$branch" ]; then
            remote="detached"
        elif git -C "$wt" show-ref --verify --quiet "refs/remotes/origin/$branch"; then
            remote_head="$(git -C "$wt" rev-parse "origin/$branch" 2>/dev/null || true)"
            if [ "$remote_head" = "$head" ]; then
                remote="pushed"
            else
                ahead="$(git -C "$wt" rev-list --count "origin/$branch..HEAD" 2>/dev/null || echo '?')"
                remote="ahead${ahead}"
            fi
        else
            remote="no-remote"
        fi

        pr="-"
        if [ -n "$prs" ] && [ -n "$branch" ]; then
            found_pr="$(jq -r --arg b "$branch" '.[] | select(.head==$b) | "#\(.number)/\(.state)"' "$prs" 2>/dev/null | head -1 || true)"
            [ -n "$found_pr" ] && pr="$found_pr"
        fi

        case "$dirty" in
            wip:*) bucket="hold-wip" ;;
            *)
                case "$pr" in
                    */open|*/draft) bucket="hold-open-pr" ;;
                    *)
                        if [ "$merged" = "YES" ] || [ "$pr" != "-" ]; then
                            bucket="safe"
                        else
                            bucket="review"
                        fi
                        ;;
                esac
                ;;
        esac

        printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' \
            "$size" "$age" "$merged" "$dirty" "$remote" "$pr" "$bucket" "$wt"
    done
)"

if [ -n "$rows" ]; then
    printf '%s\n' "$rows" | sort -t$'\t' -k1,1 -rh
fi
