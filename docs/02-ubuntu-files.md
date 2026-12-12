# Ubuntu 基础文件操作

对应视频 1.2《Ubuntu 操作系统》及第一讲课件第 27 页。用 Ctrl+Alt+T 打开终端。下面七条是课件列出的基础文件操作命令。

| 命令 | 用途 | 例子 |
| --- | --- | --- |
| `ls` | 列出目录内容，`-a` 含隐藏文件 | `ls -la` |
| `mkdir` | 创建目录 | `mkdir logs` |
| `cd` | 切换工作目录，`..` 表示上一级 | `cd logs` |
| `pwd` | 显示当前目录的绝对路径 | `pwd` |
| `cp` | 复制，保留原文件 | `cp status.txt status-copy.txt` |
| `mv` | 移动或重命名 | `mv status-copy.txt archive.txt` |
| `rm` | 删除指定文件 | `rm -i archive.txt` |

**一遍做完的练习**　先建一个独立的临时目录。每次运行都会新建目录，可重复练习。`printf` 用来生成练习文件，不属于上表七条命令。

```bash
practice_dir=$(mktemp -d)
cd "$practice_dir"
mkdir logs
cd logs
pwd
printf 'robot_1 started\n' > status.txt
cp status.txt status-copy.txt
ls -l
mv status-copy.txt archive.txt
ls -l
rm -i archive.txt
ls -l
```

执行 `rm -i` 时输入 `y` 并回车。最终应只剩 `status.txt`。作业截图可保留 `pwd`、输入的命令及三次 `ls -l` 的输出，这样能看清复制、改名和删除的结果。
