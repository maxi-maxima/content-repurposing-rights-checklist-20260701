# 内容再利用版权清单检查器

A CSV checklist gate for creators reusing media assets in AI-generated videos and posts.

## 解决的痛点
AI video and content automation make it easy to reuse assets without tracking rights, attribution, or commercial-use status. Small teams need a simple pre-publish gate.

## 为什么现在值得做
Trending AI media tools and automation workflows increase licensing mistakes. A local, dependency-free checklist is practical for creators and developer marketers.

## 安装 / 运行
需要 Python 3.10+，无第三方依赖。

```bash
python src/content_repurposing_rights_checklist_20260701.py --help
python src/content_repurposing_rights_checklist_20260701.py examples/assets.csv
python tests/self_check.py
```

## 示例
示例输入位于 `examples/`。

```bash
python src/content_repurposing_rights_checklist_20260701.py examples/assets.csv
```

输出：

```text
assets=1 issues=0
```

## 路线图
- Generate attribution blocks
- Add Creative Commons URL validation
- Export Notion/Markdown inventory

## 许可证
MIT
