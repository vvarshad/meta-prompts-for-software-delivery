#!/bin/sh
# init.sh - Meta-Prompt Framework Bootstrap Script
# Installs editor rules and templates to target repositories.

set -e

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

log_info() {
    printf "${BLUE}[INFO]${NC} %s\n" "$1"
}

log_success() {
    printf "${GREEN}[SUCCESS]${NC} %s\n" "$1"
}

log_warn() {
    printf "${YELLOW}[WARN]${NC} %s\n" "$1"
}

log_error() {
    printf "${RED}[ERROR]${NC} %s\n" "$1"
}

# Print banner
echo "===================================================="
echo "   Meta-Prompt Framework Initializer"
echo "===================================================="

# Default values
TARGET_DIR=""
IDE_CHOICE=""
COPY_TEMPLATES=""
FORCE=0
NON_INTERACTIVE=0

# Help usage
show_help() {
    echo "Usage: $0 [options]"
    echo ""
    echo "Options:"
    echo "  -t, --target DIR      Target project directory"
    echo "  -i, --ide IDE         IDE configuration to copy: cursor, claude, windsurf, copilot, all, none"
    echo "  -m, --templates       Copy VISION_MISSION.md and AGENTS.md templates"
    echo "  -f, --force           Overwrite existing files without prompting"
    echo "  -y, --yes             Non-interactive mode (uses defaults if options not specified)"
    echo "  -h, --help            Show this help message"
    exit 0
}

# Parse arguments
while [ $# -gt 0 ]; do
    case "$1" in
        -t|--target)
            TARGET_DIR="$2"
            shift 2
            ;;
        -i|--ide)
            IDE_CHOICE="$2"
            shift 2
            ;;
        -m|--templates)
            COPY_TEMPLATES="y"
            shift
            ;;
        -f|--force)
            FORCE=1
            shift
            ;;
        -y|--yes)
            NON_INTERACTIVE=1
            shift
            ;;
        -h|--help)
            show_help
            ;;
        *)
            log_error "Unknown option: $1"
            show_help
            ;;
    esac
done

# Run interactive prompts if not in non-interactive mode and variables are empty
if [ "$NON_INTERACTIVE" -eq 0 ]; then
    if [ -z "$TARGET_DIR" ]; then
        printf "Enter the target project directory (default: current directory '.'): "
        read -r input_dir
        TARGET_DIR="${input_dir:-.}"
    fi

    if [ -z "$IDE_CHOICE" ]; then
        echo "Select IDE rules configuration to copy:"
        echo "  1) Cursor (.cursor/rules/)"
        echo "  2) Claude Code (.claude/rules/)"
        echo "  3) Windsurf (.windsurf/rules/)"
        echo "  4) GitHub Copilot (.github/copilot-instructions.md)"
        echo "  5) All rules"
        echo "  6) None"
        printf "Choice (1-6, default: 5): "
        read -r input_ide
        case "${input_ide:-5}" in
            1) IDE_CHOICE="cursor" ;;
            2) IDE_CHOICE="claude" ;;
            3) IDE_CHOICE="windsurf" ;;
            4) IDE_CHOICE="copilot" ;;
            5) IDE_CHOICE="all" ;;
            6) IDE_CHOICE="none" ;;
            *) IDE_CHOICE="all" ;;
        esac
    fi

    if [ -z "$COPY_TEMPLATES" ]; then
        printf "Copy VISION_MISSION.md and AGENTS.md templates? (y/n, default: y): "
        read -r input_templates
        COPY_TEMPLATES="${input_templates:-y}"
    fi
else
    # Set defaults for non-interactive mode if not specified
    TARGET_DIR="${TARGET_DIR:-.}"
    IDE_CHOICE="${IDE_CHOICE:-all}"
    COPY_TEMPLATES="${COPY_TEMPLATES:-y}"
fi

# Resolve target directory to absolute path
mkdir -p "$TARGET_DIR"
TARGET_DIR="$(cd "$TARGET_DIR" && pwd)"
log_info "Target directory: $TARGET_DIR"

# Helper function to copy files safely
copy_file() {
    src="$1"
    dest="$2"
    
    if [ ! -f "$src" ]; then
        log_error "Source file does not exist: $src"
        return 1
    fi

    dest_dir="$(dirname "$dest")"
    mkdir -p "$dest_dir"

    if [ -f "$dest" ] && [ "$FORCE" -eq 0 ]; then
        printf "${YELLOW}[WARN]${NC} File already exists: $(basename "$dest"). Overwrite? (y/n): "
        read -r confirm
        if [ "$confirm" != "y" ] && [ "$confirm" != "Y" ]; then
            log_info "Skipped: $dest"
            return 0
        fi
    fi

    cp "$src" "$dest"
    log_success "Copied: $(basename "$src") -> $dest"
}

# Copy selected rules
copy_cursor() {
    log_info "Copying Cursor rules..."
    copy_file "$SCRIPT_DIR/.cursor/rules/generic_prompts_creator_for_AI_agents.mdc" "$TARGET_DIR/.cursor/rules/generic_prompts_creator_for_AI_agents.mdc"
    copy_file "$SCRIPT_DIR/.cursor/rules/generic_prompts_creator_for_AI_agents_usage.mdc" "$TARGET_DIR/.cursor/rules/generic_prompts_creator_for_AI_agents_usage.mdc"
}

copy_claude() {
    log_info "Copying Claude Code rules..."
    copy_file "$SCRIPT_DIR/.claude/rules/generic_prompts_creator_for_AI_agents.md" "$TARGET_DIR/.claude/rules/generic_prompts_creator_for_AI_agents.md"
    copy_file "$SCRIPT_DIR/.claude/rules/generic_prompts_creator_for_AI_agents_usage.md" "$TARGET_DIR/.claude/rules/generic_prompts_creator_for_AI_agents_usage.md"
}

copy_windsurf() {
    log_info "Copying Windsurf rules..."
    copy_file "$SCRIPT_DIR/.windsurf/rules/generic_prompts_creator_for_AI_agents.md" "$TARGET_DIR/.windsurf/rules/generic_prompts_creator_for_AI_agents.md"
    copy_file "$SCRIPT_DIR/.windsurf/rules/generic_prompts_creator_for_AI_agents_usage.md" "$TARGET_DIR/.windsurf/rules/generic_prompts_creator_for_AI_agents_usage.md"
}

copy_copilot() {
    log_info "Copying GitHub Copilot instructions..."
    copy_file "$SCRIPT_DIR/.github/copilot-instructions.md" "$TARGET_DIR/.github/copilot-instructions.md"
}

case "$IDE_CHOICE" in
    cursor)
        copy_cursor
        ;;
    claude)
        copy_claude
        ;;
    windsurf)
        copy_windsurf
        ;;
    copilot)
        copy_copilot
        ;;
    all)
        copy_cursor
        copy_claude
        copy_windsurf
        copy_copilot
        ;;
    none)
        log_info "Skipping IDE rules copy."
        ;;
    *)
        log_error "Invalid IDE choice: $IDE_CHOICE"
        exit 1
        ;;
esac

# Copy templates
if [ "$COPY_TEMPLATES" = "y" ] || [ "$COPY_TEMPLATES" = "Y" ]; then
    log_info "Copying templates (VISION_MISSION.md, AGENTS.md)..."
    copy_file "$SCRIPT_DIR/templates/VISION_MISSION.md" "$TARGET_DIR/VISION_MISSION.md"
    copy_file "$SCRIPT_DIR/templates/AGENTS.md" "$TARGET_DIR/AGENTS.md"
fi

log_success "Bootstrap complete! Enjoy your Meta-Prompt workspace."
