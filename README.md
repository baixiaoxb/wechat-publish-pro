# wechat-publish-pro - 微信公众号自动化发布

📱 微信公众号文章自动化发布工具

## 安装

```bash
# 1. 克隆 skill
cd ~/.openclaw/workspace/skills/wechat-publish-pro

# 2. 安装依赖
pip install Pillow requests --user

# 3. 配置公众号凭证
cp credentials/wechat.json.example ~/.openclaw/credentials/wechat.json
# 编辑文件，填入你的 AppID 和 AppSecret
```

## 快速使用

```bash
# 发布文章
python3 scripts/wechat_publish_article.py \
  --title "文章标题" \
  --content article.md \
  --images img1.jpg img2.jpg \
  --cover img1.jpg \
  --preview "your_wechat_id"
```

## 文档

详细文档请查看 `SKILL.md`

## 文件结构

```
wechat-publish-pro/
├── SKILL.md              # Skill 说明文档
├── README.md             # 本文件
└── scripts/
    ├── wechat_publish_article.py    # 主程序
    ├── wechat_upload_image.py       # 图片上传
    ├── wechat_markdown_to_html.py   # Markdown 转 HTML
    ├── wechat_manual_test.sh        # 手动测试
    └── test_publish_article.py      # 自动化测试
```

## 测试

```bash
# 运行自动化测试
python3 scripts/test_publish_article.py

# 手动测试
bash scripts/wechat_manual_test.sh
```

## 状态

✅ 生产就绪 - 2026-03-06
