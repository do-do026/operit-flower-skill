#!/bin/sh
# install.sh — 安装每日一花 skill 到 Operit
SKILL_NAME="operit-flower-skill"
REPO_DIR="$(cd "$(dirname "$0")" && pwd)"
SKILLS_DIR="/sdcard/Download/Operit/skills"
DEST="$SKILLS_DIR/$SKILL_NAME"

echo "🌸 每日一花 · Skill 安装"
echo ""

if [ -d "$DEST" ]; then
    echo "⚠️  已存在 $DEST"
    echo "   运行 git pull 更新，或手动删除后重新安装"
    exit 1
fi

if [ ! -d "$SKILLS_DIR" ]; then
    echo "❌ Operit skills 目录不存在: $SKILLS_DIR"
    exit 1
fi

cp -r "$REPO_DIR" "$DEST"
echo "✅ 已安装到 $DEST"
echo ""
echo "现在在对话中说「每日一花」试试吧 🌸"