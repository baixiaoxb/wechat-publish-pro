# 贡献指南

感谢你为 wechat-publish-pro 项目做出贡献！

## 如何贡献

### 1. 报告问题

发现问题？[创建 Issue](https://github.com/openclaw/wechat-publish-pro/issues)

报告问题时请提供：
- 问题描述
- 复现步骤
- 预期行为
- 实际行为
- 环境信息（Python 版本、操作系统等）
- 错误日志

### 2. 提交代码

#### Fork 项目
```bash
# 在 GitHub 上 Fork 项目
# 然后克隆到本地
git clone https://github.com/YOUR_USERNAME/wechat-publish-pro.git
cd wechat-publish-pro
```

#### 创建分支
```bash
git checkout -b feature/your-feature-name
```

#### 开发环境
```bash
# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows

# 安装开发依赖
pip install -e ".[dev]"
```

#### 编写代码

遵循以下规范：
- 使用 Python 3.8+ 语法
- 遵循 PEP 8 代码规范
- 添加必要的注释和文档
- 编写单元测试

#### 运行测试
```bash
# 运行所有测试
pytest

# 运行代码检查
flake8 scripts/
black --check scripts/
```

#### 提交更改
```bash
git add .
git commit -m "feat: 添加新功能"
```

提交信息格式：
- `feat:` 新功能
- `fix:` 修复 bug
- `docs:` 文档更新
- `style:` 代码格式调整
- `refactor:` 代码重构
- `test:` 测试相关
- `chore:` 构建/工具相关

#### 推送代码
```bash
git push origin feature/your-feature-name
```

#### 创建 Pull Request

在 GitHub 上创建 Pull Request，描述你的更改。

### 3. 改进文档

文档同样重要！欢迎改进：
- README.md
- SKILL.md
- 代码注释
- 使用示例

## 开发规范

### 代码风格

- 遵循 [PEP 8](https://pep8.org/)
- 使用 Black 格式化代码
- 使用 Flake8 进行代码检查
- 行宽限制：100 字符

### 命名规范

- 变量和函数：小写 + 下划线 (`snake_case`)
- 类名：大驼峰 (`PascalCase`)
- 常量：全大写 + 下划线 (`UPPER_CASE`)
- 私有方法/变量：单下划线前缀 (`_private`)

### 测试要求

- 新功能必须包含单元测试
- 保持测试覆盖率 > 80%
- 测试文件命名：`test_*.py`

### 文档要求

- 公共函数必须有 docstring
- 使用 Google 风格的 docstring
- 包含参数说明和返回值说明

示例：
```python
def upload_image(access_token, image_path):
    """
    上传图文消息图片
    
    Args:
        access_token (str): 接口调用凭证
        image_path (str): 本地图片路径
    
    Returns:
        dict: 包含图片 URL 的响应数据
    
    Raises:
        FileNotFoundError: 图片文件不存在
        requests.RequestException: 网络请求失败
    """
    pass
```

## 版本发布

### 版本号规范

遵循 [Semantic Versioning](https://semver.org/)：
- `MAJOR.MINOR.PATCH` (主版本号。次版本号。修订号)
- `1.0.0` - 首次稳定发布
- `1.1.0` - 新功能
- `1.1.1` - Bug 修复

### 发布流程

1. 更新版本号（`setup.py`, `pyproject.toml`）
2. 更新 CHANGELOG.md
3. 创建 Git 标签
4. 发布到 PyPI
5. 创建 GitHub Release

## 行为准则

### 我们的承诺

为了营造一个开放和友好的环境，我们承诺：
- 使用友好和包容的语言
- 尊重不同的观点和经验
- 优雅地接受建设性批评
- 关注对社区最有利的事情
- 对其他社区成员表示同理心

### 不可接受的行为

- 使用性化的语言或图像
- 人身攻击或侮辱性评论
- 公开或私下骚扰
- 未经许可发布他人信息
- 其他不道德或不专业的行为

## 许可证

本项目采用 MIT 许可证。提交代码即表示你同意将代码授权在 MIT 许可证下发布。

## 问题？

有任何问题或建议？欢迎：
- [创建 Issue](https://github.com/openclaw/wechat-publish-pro/issues)
- [发起讨论](https://github.com/openclaw/wechat-publish-pro/discussions)
- 联系维护者

---

感谢你的贡献！🎉
