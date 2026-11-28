# 文献知识库｜HYB36

**先按研究问题查 [索引](INDEX.md)，或直接打开 [四川盆地 PGW 专题](topics/sichuan-pgw.md)。** 正式卡片只维护一份，本库不保存 PDF。Zotero 以 DOI 或已核实的条目标识关联，未匹配时可继续阅读。

在库根目录打开 Codex，发 PDF 默认入库；正常追问默认归档有用澄清；“只讨论，不记录”不写文件；“本篇结束”或“同步文献库”才发布到私库。行为约定见 [AGENTS.md](AGENTS.md)。不会把其他目录里的对话自动收进来。

## 新电脑与服务器

使用有私库读取权限的账号或单位允许的只读凭据，**不要把 token 写进 URL 或笔记**。

```sh
git clone https://github.com/HYB36/literature-kb.git
cd literature-kb
git pull --ff-only
```

直接读 Markdown、查看 INDEX 或在库根运行 Codex 即可。服务器不必安装 Zotero 或解析技能；若在模拟目录用 Codex，请指明这个克隆的位置。在新机器生成新卡才需配置 PDF 和技能。若不联网，可完整复制文件夹（需要 Git 历史时包含隐藏的 .git）；查阅不依赖本机路径。

## 维护

用 Python 3.8+ 标准库在仓库根运行 `python tools/index.py` 重建索引；`python tools/index.py --check` 校验 DOI、文件名、相对链接和索引是否最新。在 Linux 可把 python 换成 python3。本地主写，服务器读。未提交/未推送的修改不等于云端已有。冲突不强推，离线先保留本地记录。

示例查询：“哪些研究显式考虑风扰动？”“固定 RH 时 q 会不会变？”“CTRL 的区域夜峰和水汽净输入应该如何检验？” 卡片页码为原始 PDF 页序，复现实验前回原文核对。
