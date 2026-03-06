# GitHub 发布指南

本指南说明如何将 wechat-publish-pro 发布到 GitHub。

---

## 📋 准备工作

### 1. 已创建的文件

✅ 必需文件：
- `SKILL.md` - 功能文档
- `README.md` - 项目说明
- `LICENSE` - MIT 许可证
- `.gitignore` - Git 忽略文件
- `setup.py` - 安装脚本
- `pyproject.toml` - 项目配置
- `CONTRIBUTING.md` - 贡献指南
- `CHANGELOG.md` - 更新日志

✅ GitHub 特定文件：
- `.github/workflows/python-package.yml` - CI/CD 配置
- `.github/ISSUE_TEMPLATE/bug_report.md` - Bug 报告模板
- `.github/ISSUE_TEMPLATE/feature_request.md` - 功能请求模板
- `.github/PULL_REQUEST_TEMPLATE.md` - PR 模板

---

## 🚀 发布步骤

### 步骤 1: 创建 GitHub 仓库

1. 登录 GitHub
2. 访问 https://github.com/new
3. 创建新仓库：
   - **Repository name**: `wechat-publish-pro`
   - **Description**: 微信公众号自动化发布工具
   - **Visibility**: Public
   - ✅ 不要初始化 README/.gitignore/LICENSE（我们已有）

### 步骤 2: 初始化 Git 仓库

```bash
cd ~/.openclaw/workspace/skills/wechat-publish-pro

# 初始化 Git
git init

# 添加所有文件
git add .

# 首次提交
git commit -m "Initial release: v1.0.0 - 微信公众号自动化发布工具"
```

### 步骤 3: 关联 GitHub 仓库

```bash
# 添加远程仓库（替换为你的用户名）
git remote add origin https://github.com/YOUR_USERNAME/wechat-publish-pro.git

# 推送到 GitHub
git branch -M main
git push -u origin main
```

### 步骤 4: 创建 Git 标签

```bash
# 创建版本标签
git tag -a v1.0.0 -m "Release v1.0.0 - Initial stable release"

# 推送标签
git push origin --tags
```

### 步骤 5: 配置 GitHub Actions

CI/CD 配置文件已创建：
- `.github/workflows/python-package.yml`

**功能**：
- 自动测试（Python 3.8-3.12）
- 代码检查（flake8, black）
- 自动发布到 PyPI（创建标签时）

**需要配置 PyPI**：
1. 在 PyPI 创建账户：https://pypi.org/
2. 生成 API Token
3. 在 GitHub 仓库 Settings → Secrets and variables → Actions
4. 添加 Secret: `PYPI_API_TOKEN`

---

## 📦 发布到 PyPI

### 方式 1: 自动（推荐）

创建 Git 标签后自动发布：

```bash
git tag -a v1.0.1 -m "Release v1.0.1"
git push origin --tags
```

GitHub Actions 会自动：
1. 运行测试
2. 构建包
3. 发布到 PyPI

### 方式 2: 手动

```bash
# 安装构建工具
pip install build twine

# 构建包
python -m build

# 测试上传（TestPyPI）
twine upload --repository testpypi dist/*

# 正式上传
twine upload dist/*
```

---

## 📝 README 更新

将 `README_TEMPLATE.md` 重命名为 `README.md`：

```bash
mv README_TEMPLATE.md README.md
git add README.md
git commit -m "docs: update README for GitHub"
git push
```

---

## 🏷️ 创建 GitHub Release

1. 访问仓库 → Releases → Create a new release
2. 选择标签：`v1.0.0`
3. 填写发布信息：
   - **标题**: v1.0.0 - Initial Release
   - **内容**: 从 CHANGELOG.md 复制
4. 点击 "Publish release"

---

## ✅ 检查清单

发布前确认：

- [ ] 所有文件已添加到 Git
- [ ] .gitignore 正确配置（不包含 credentials）
- [ ] LICENSE 文件存在
- [ ] README.md 完整
- [ ] setup.py 版本号正确
- [ ] pyproject.toml 配置正确
- [ ] GitHub Actions 配置完成
- [ ] PyPI API Token 已配置
- [ ] 测试通过
- [ ] 代码格式化通过

---

## 🔗 相关链接

- [GitHub 文档](https://docs.github.com/)
- [PyPI 发布指南](https://packaging.python.org/tutorials/packaging-projects/)
- [Semantic Versioning](https://semver.org/)
- [GitHub Actions 文档](https://docs.github.com/en/actions)

---

## 📊 发布后

### 推广

1. 在社交媒体分享
2. 添加到 OpenClaw 技能商店
3. 撰写使用教程
4. 创建演示视频

### 维护

1. 及时回复 Issues
2. 定期更新依赖
3. 收集用户反馈
4. 持续改进功能

---

## 🎉 完成！

发布成功后，你的项目将出现在：
- GitHub: https://github.com/YOUR_USERNAME/wechat-publish-pro
- PyPI: https://pypi.org/project/wechat-publish-pro/

用户可以通过以下命令安装：
```bash
pip install wechat-publish-pro
```

---

**祝发布顺利！** 🚀
