#!/usr/bin/env sh
# master-architect installer (macOS / Linux / Git Bash).
# Usage: sh install.sh [claude|codex|copilot|all]   (default: claude)
set -e
TARGET="${1:-claude}"
PKG="$(cd "$(dirname "$0")" && pwd)"
SRC="$PKG/master-architect"
[ -f "$SRC/SKILL.md" ] || { echo "master-architect/SKILL.md not found next to install.sh"; exit 1; }
STAMP="$(date +%Y%m%d-%H%M%S)"
BACKUP="$HOME/.claude/skill-backups"

install_skill() {  # $1 = skills root, $2 = label
  mkdir -p "$1"
  if [ -d "$1/master-architect" ]; then
    mkdir -p "$BACKUP"
    tar -czf "$BACKUP/master-architect_$2_$STAMP.tar.gz" -C "$1" master-architect
    rm -rf "$1/master-architect"
    echo "  backed up old skill -> $BACKUP/master-architect_$2_$STAMP.tar.gz"
  fi
  cp -R "$SRC" "$1/master-architect"
  find "$1/master-architect" -name __pycache__ -type d -prune -exec rm -rf {} + 2>/dev/null || true
  echo "  installed skill -> $1/master-architect"
}

case "$TARGET" in
  claude|all)
    echo "Claude Code:"; install_skill "$HOME/.claude/skills" claude
    mkdir -p "$HOME/.claude/agents"; cp "$SRC"/agents/ma-*.md "$HOME/.claude/agents/"
    echo "  installed 10 agents -> $HOME/.claude/agents" ;;
esac
case "$TARGET" in codex|all) echo "OpenAI Codex CLI:"; install_skill "$HOME/.codex/skills" codex ;; esac
case "$TARGET" in copilot|all) echo "GitHub Copilot CLI:"; install_skill "$HOME/.copilot/skills" copilot ;; esac

echo
echo "Python libraries used by the scripts: pip install ezdxf shapely matplotlib"
echo "Check: python ~/.claude/skills/master-architect/scripts/validate_skill.py --run-tests"
