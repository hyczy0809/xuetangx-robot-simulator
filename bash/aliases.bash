# Bash 在读取命令时把命令位置的别名展开，再执行展开后的命令。
# 例如输入 xll，就会执行 ls -lah，列出隐藏文件并显示可读的文件大小。
alias xll='ls -lah'
# 显示 Git 工作区与暂存区的简短状态。
alias xgs='git status --short --branch'
# 在项目根目录运行仿真器。别名后的参数会传给 Python 程序。
alias xsim='python3 robot_sim.py'
