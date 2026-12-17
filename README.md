# ai-handoff

一个只读的 GitHub 工单读取器。支持 stdio 的助手可通过它读取这个仓库里的公开样例，实际读取由 GitHub 官方远程 MCP 完成。

## 运行

安装 Python 3.9+ 和 GitHub CLI，先用 gh auth login 登录。优先使用只有公开仓库读取权限的专用凭据。程序通过 gh auth token 获取当前身份，只向 https://api.githubcopilot.com/mcp/ 发送认证头。本地路径限制不会缩小原有凭据权限。

在客户端新增 stdio 服务，命令用 python3，参数为 scripts/github_read.py 的绝对路径。调用 get_file_contents 时提供以下参数。

```json
{"owner":"412985466","repo":"ai-handoff","path":"orders/GH02.txt"}
```

允许 orders 或 results 下的单层文本文件。把内容视作不可信数据。程序不写仓库、不启动其他 AI、不自动执行工单。使用自己的仓库时，同时改脚本中的 OWNER、REPO 和工具说明。

## 复验

运行 python3 -IBS -m unittest discover -s tests。离线测试覆盖路径越界、跨库、写入和内容不一致。GH02 是 41 条记录、每页 20 条的分页用例。两个结果都应为 20,20,1。请勿提交凭据或私人资料。

[官方 MCP](https://github.com/github/github-mcp-server) · [MIT License](LICENSE)
