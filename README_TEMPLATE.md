# 📱 微信公众号自动化发布工具

[![Python 版本](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![许可证](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![PyPI 版本](https://img.shields.io/badge/pypi-v1.0.0-orange.svg)](https://pypi.org/project/wechat-publish-pro/)
[![GitHub Stars](https://img.shields.io/github/stars/openclaw/wechat-publish-pro.svg)](https://github.com/openclaw/wechat-publish-pro/stargazers)
[![GitHub Issues](https://img.shields.io/github/issues/openclaw/wechat-publish-pro.svg)](https://github.com/openclaw/wechat-publish-pro/issues)

🚀 **一键发布微信公众号文章** - 支持图片上传、Markdown 转 HTML、草稿箱保存、预览和群发全流程

---

## ✨ 功能特性

- 🖼️ **图片上传** - 自动压缩、批量上传
- 🎨 **封面图处理** - 永久素材上传获取 media_id
- 📝 **Markdown 转 HTML** - 完美转换列表/emoji/段落
- 💾 **草稿箱保存** - 自动保存草稿
- 📱 **预览发送** - 发送到微信号预览
- 📢 **群发推送** - 自动群发（需谨慎）
- 🔄 **Unicode 支持** - 中文和 emoji 正常显示

---

## 🚀 快速开始

### 安装

```bash
# 方式 1: 从 PyPI 安装
pip install wechat-publish-pro

# 方式 2: 从源码安装
git clone https://github.com/openclaw/wechat-publish-pro.git
cd wechat-publish-pro
pip install -e .
```

### 配置

创建配置文件 `~/.openclaw/credentials/wechat.json`:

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

> **获取方式**: 登录 [微信公众平台](https://mp.weixin.qq.com) → 开发 → 基本配置

### 使用

```bash
# 基础用法
wechat-publish-article \
  --title "文章标题" \
  --content article.md \
  --images img1.jpg img2.jpg

# 指定封面图
wechat-publish-article \
  --title "文章标题" \
  --content article.md \
  --images img1.jpg img2.jpg img3.jpg \
  --cover img1.jpg

# 发送预览
wechat-publish-article \
  --title "文章标题" \
  --content article.md \
  --images img1.jpg \
  --preview "your_wechat_id"
```

---

## 📖 文档

- [完整文档](SKILL.md)
- [使用示例](examples/)
- [API 参考](docs/API.md)
- [常见问题](docs/FAQ.md)

---

## 📋 命令行参数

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

---

## 💻 Python API

```python
from wechat_publish_pro import WechatPublisher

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

---

## 🧪 测试

```bash
# 安装测试依赖
pip install -e ".[dev]"

# 运行测试
pytest

# 代码检查
flake8 scripts/
black --check scripts/
```

---

## 📊 系统要求

- Python 3.8+
- 微信公众号（订阅号/服务号）
- 依赖库：
  - requests >= 2.28.0
  - Pillow >= 9.0.0

---

## ⚠️ 注意事项

1. **群发谨慎使用** - 订阅号每天只有 1 次机会
2. **先预览后群发** - 确保格式正确
3. **图片压缩** - 超过 1MB 自动压缩
4. **access_token** - 自动缓存 2 小时
5. **Unicode 编码** - 已修复中文显示问题

---

## 🤝 贡献

欢迎贡献代码、报告问题或提出建议！

详见 [贡献指南](CONTRIBUTING.md)

### 主要贡献者

- OpenClaw Team

---

## 📄 许可证

本项目采用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。

---

## 🙏 致谢

感谢所有为这个项目做出贡献的人！

---

## 📬 联系方式

- GitHub Issues: [提交问题](https://github.com/openclaw/wechat-publish-pro/issues)
- 邮箱：openclaw@example.com

---

**如果这个项目对你有帮助，请给个 ⭐ Star 支持一下！**
