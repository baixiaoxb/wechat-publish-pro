---
name: wechat-publish-pro
description: 微信公众号自动化发布 - 图片上传、Markdown 转 HTML、草稿箱保存、预览/群发全流程
metadata:
  openclaw:
    emoji: "📱"
    category: "social"
    tags: ["wechat", "mp", "official-account", "publish", "automation"]
---

# 微信公众号自动化发布

📱 微信公众号文章自动化发布工具，支持图片上传、Markdown 转 HTML、草稿箱保存、预览和群发全流程。

## 功能特性

- ✅ **图片上传** - 自动压缩、批量上传
- ✅ **封面图处理** - 永久素材上传获取 media_id
- ✅ **Markdown 转 HTML** - 完美转换列表/emoji/段落
- ✅ **草稿箱保存** - 自动保存草稿
- ✅ **预览发送** - 发送到微信号预览
- ✅ **群发推送** - 自动群发（需谨慎）

## 快速开始

### 1. 配置公众号凭证

创建 `~/.openclaw/credentials/wechat.json`:

```json
{
  "version": 1,
  "accounts": {
    "default": {
      "appId": "你的公众号 AppID",
      "appSecret": "你的公众号 AppSecret",
      "type": "official_account",
      "status": "active"
    }
  }
}
```

**获取方式**:
1. 登录 https://mp.weixin.qq.com
2. 进入 **开发 → 基本配置**
3. 获取 AppID 和 AppSecret

### 2. 安装依赖

```bash
pip install Pillow requests --user
```

### 3. 发布文章

```bash
# 基础用法
python3 ~/.openclaw/scripts/wechat_publish_article.py \
  --title "文章标题" \
  --content article.md \
  --images img1.jpg img2.jpg

# 指定封面图
python3 ~/.openclaw/scripts/wechat_publish_article.py \
  --title "文章标题" \
  --content article.md \
  --images img1.jpg img2.jpg img3.jpg \
  --cover img1.jpg

# 发送预览
python3 ~/.openclaw/scripts/wechat_publish_article.py \
  --title "文章标题" \
  --content article.md \
  --images img1.jpg \
  --preview "your_wechat_id"
```

## 命令行参数

| 参数 | 说明 | 必填 | 示例 |
|------|------|------|------|
| `--title, -t` | 文章标题 | ✅ | `"标题"` |
| `--author, -a` | 作者 | ❌ | `"OpenClaw"` |
| `--digest, -d` | 摘要 | ❌ | `"摘要内容"` |
| `--content, -c` | Markdown 文件 | ✅ | `article.md` |
| `--images, -i` | 图片列表 | ❌ | `img1.jpg img2.jpg` |
| `--cover` | 封面图 | ❌ | `cover.jpg` |
| `--preview, -p` | 预览微信号 | ❌ | `your_id` |
| `--publish` | 自动群发 | ❌ | （慎用） |
| `--output, -o` | 输出结果 | ❌ | `result.json` |

## Python API 调用

```python
from wechat_publish_article import WechatPublisher

# 创建发布器
publisher = WechatPublisher()

# 执行发布
result = publisher.publish_full(
    title="AI 工具提效：10 个神器",
    author="OpenClaw",
    digest="每天少加班 2 小时",
    markdown_content="# 文章内容...",
    image_paths=['cover.jpg', 'img1.jpg'],
    cover_image_path='cover.jpg',
    preview_to='your_wechat_id',
    auto_publish=False
)

if result['success']:
    print(f"✅ 发布成功！Media ID: {result['media_id']}")
else:
    print(f"❌ 发布失败：{result.get('error')}")
```

## 完整发布流程

```
1. 获取 access_token (自动缓存 2 小时)
   ↓
2. 上传正文图片 (uploadimg)
   → 返回图片 URL
   ↓
3. 上传封面图 (material/add_material)
   → 返回 media_id
   ↓
4. Markdown → HTML
   → 替换图片 URL
   ↓
5. 保存到草稿箱 (draft/add)
   → 返回草稿 media_id
   ↓
6. 发送预览 (可选)
   → 微信号接收预览
   ↓
7. 群发推送 (可选/谨慎)
   → 粉丝收到推送
```

## 限制说明

| 项目 | 限制 | 建议 |
|------|------|------|
| **标题** | ≤ 64 字节 | 约 32 个中文字 |
| **作者** | ≤ 20 字节 | "OpenClaw" |
| **摘要** | ≤ 120 字节 | 约 60 个中文字 |
| **正文** | ≤ 20,000 字 | 建议 15,000 以内 |
| **图片格式** | JPG/PNG | 统一 JPG |
| **图片大小** | < 1MB | 自动压缩 |
| **群发次数** | 订阅号 1 次/天 | 服务号 4 次/月 |

## 常见错误

| 错误码 | 错误 | 解决方案 |
|--------|------|---------|
| 40007 | invalid media_id | 使用永久素材 API |
| 45110 | author size out of limit | 缩短作者名 |
| 45003 | title size out of limit | 缩短标题 |
| 40001 | invalid credential | 刷新 access_token |

## 依赖库

```bash
pip install Pillow requests --user
```

## 相关脚本

| 脚本 | 用途 |
|------|------|
| `wechat_publish_article.py` | **完整发布流程** |
| `wechat_upload_image.py` | 图片上传工具 |
| `wechat_markdown_to_html.py` | Markdown 转 HTML |
| `wechat_manual_test.sh` | 手动测试脚本 |
| `test_publish_article.py` | 自动化测试 |

## 示例

### 示例 1: 发布 Markdown 文章

```bash
# 准备文章
cat > article.md << 'EOF'
# AI 工具提效

## 开篇
忙到晚上 9 点，感觉一天什么都没干完？

## 工具列表
1. OpenClaw - 自动化工作流
2. Notion AI - 笔记写作
3. 秘塔写作猫 - 中文纠错
EOF

# 发布
python3 ~/.openclaw/scripts/wechat_publish_article.py \
  --title "AI 工具提效" \
  --content article.md \
  --images cover.jpg \
  --preview "your_wechat_id"
```

### 示例 2: 批量发布系列文章

```bash
# 上集
python3 ~/.openclaw/scripts/wechat_publish_article.py \
  --title "AI 工具提效（上）" \
  --content part1.md \
  --images cover1.jpg

# 下集
python3 ~/.openclaw/scripts/wechat_publish_article.py \
  --title "AI 工具提效（下）" \
  --content part2.md \
  --images cover2.jpg
```

## 注意事项

1. **群发谨慎使用** - 订阅号每天只有 1 次机会
2. **先预览后群发** - 确保格式正确
3. **图片压缩** - 超过 1MB 自动压缩
4. **access_token** - 自动缓存 2 小时
5. **Unicode 编码** - 已修复中文显示问题

## 故障排查

### 问题 1: 找不到 access_token

```bash
# 检查配置文件
cat ~/.openclaw/credentials/wechat.json
```

### 问题 2: 中文显示为 \uXXXX

已修复，确保使用最新版本的 `wechat_publish_article.py`

### 问题 3: 列表显示乱码

已修复，使用 `wechat_markdown_to_html.py` 优化转换器

## 更新日志

- **v1.0** (2026-03-06) - 初始版本
  - ✅ 图片上传
  - ✅ Markdown 转 HTML
  - ✅ 草稿箱保存
  - ✅ Unicode 编码修复

## 相关文档

- [完整实现说明](~/.openclaw/cron/wechat-automation-complete.md)
- [使用指南](~/.openclaw/cron/wechat-image-upload-guide.md)
- [API 学习](~/.openclaw/cron/wechat-upload-image-study.md)

## 作者

OpenClaw Team

## 许可证

MIT
