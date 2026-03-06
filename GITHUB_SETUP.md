# GitHub 推送配置指南

## ⚠️ 安全警告

**不要在任何聊天中明文发送密码！**

请立即修改 GitHub 密码：https://github.com/settings/security

---

## 方式 1: SSH 密钥（推荐）

### 步骤 1: 生成 SSH 密钥

```bash
ssh-keygen -t ed25519 -C "baixiaoxb@users.noreply.github.com"
```
按提示操作（可以直接回车）

### 步骤 2: 查看公钥

```bash
cat ~/.ssh/id_ed25519.pub
```

复制输出内容（以 `ssh-ed25519` 开头）

### 步骤 3: 添加到 GitHub

1. 访问：https://github.com/settings/keys
2. 点击 **New SSH key**
3. 粘贴公钥内容
4. 点击 **Add SSH key**

### 步骤 4: 推送到 GitHub

```bash
cd ~/.openclaw/workspace/skills/wechat-publish-pro

# 创建 GitHub 仓库（先在浏览器创建）
# https://github.com/new → 仓库名：wechat-publish-pro

# 添加远程仓库
git remote add origin git@github.com:baixiaoxb/wechat-publish-pro.git

# 推送
git branch -M main
git push -u origin main
```

---

## 方式 2: Personal Access Token

### 步骤 1: 创建 Token

1. 访问：https://github.com/settings/tokens
2. 点击 **Generate new token (classic)**
3. 勾选权限：
   - ✅ `repo` (Full control of private repositories)
   - ✅ `workflow` (Update GitHub Action workflows)
4. 点击 **Generate token**
5. **复制 Token**（只显示一次！）

### 步骤 2: 使用 Token 推送

```bash
cd ~/.openclaw/workspace/skills/wechat-publish-pro

# 添加远程仓库（使用 Token）
git remote add origin https://github.com/baixiaoxb/wechat-publish-pro.git

# 推送（会提示输入密码，粘贴 Token）
git branch -M main
git push -u origin main
```

---

## 方式 3: Git Credential Manager（最简单）

### Windows/Mac

```bash
cd ~/.openclaw/workspace/skills/wechat-publish-pro

git remote add origin https://github.com/baixiaoxb/wechat-publish-pro.git
git branch -M main
git push -u origin main
```

会弹出浏览器登录 GitHub，自动完成认证。

---

## 当前状态

✅ Git 仓库已初始化  
✅ 首次提交已完成（20 个文件，2732 行代码）  
⏳ 等待 GitHub 仓库创建  

---

## 下一步

### 1. 创建 GitHub 仓库

访问：https://github.com/new

- **Repository name**: `wechat-publish-pro`
- **Description**: 微信公众号自动化发布工具
- **Visibility**: Public
- ❌ **不要**初始化 README/.gitignore/LICENSE

### 2. 选择认证方式

**推荐**: SSH 密钥（方式 1）

**备选**: Personal Access Token（方式 2）

### 3. 推送代码

```bash
cd ~/.openclaw/workspace/skills/wechat-publish-pro
git push -u origin main
```

---

## 验证推送

推送成功后，访问：
https://github.com/baixiaoxb/wechat-publish-pro

应该能看到所有文件。

---

## 后续操作

### 启用 GitHub Actions

1. 访问仓库 → **Actions**
2. 确认工作流已启用
3. 查看构建状态

### 配置 PyPI 自动发布

1. 在 PyPI 创建账户：https://pypi.org/
2. 生成 API Token
3. 在 GitHub 仓库 → Settings → Secrets and variables → Actions
4. 添加 Secret: `PYPI_API_TOKEN`

### 创建 Release

1. 访问仓库 → **Releases** → **Create a new release**
2. 选择标签：`v1.0.0`
3. 填写发布信息
4. 点击 **Publish release**

---

## 需要帮助？

运行以下命令检查状态：

```bash
cd ~/.openclaw/workspace/skills/wechat-publish-pro
git remote -v
git status
git log --oneline
```

---

**祝发布顺利！** 🚀
