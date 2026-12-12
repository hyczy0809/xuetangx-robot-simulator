#!/usr/bin/env bash
# 把本作业的自定义命令追加到当前用户的 Bash 配置。保留原有设置。
set -eu
alias_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
target="${1:-$HOME/.bashrc}"
marker='# xuetangx-robot-simulator aliases'
if [ -f "$target" ] && grep -Fxq "$marker" "$target"; then
    printf '已配置，无需重复安装\n'
    exit 0
fi
{
    printf '\n%s\n' "$marker"
    cat "$alias_dir/aliases.bash"
} >> "$target"
printf '别名已加入 %s，新开 Bash 终端即可使用。\n' "$target"
