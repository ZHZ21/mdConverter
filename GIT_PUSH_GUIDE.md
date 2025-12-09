# Git 推送指南

## 当前状态

代码已提交到本地仓库，提交信息：
```
重构项目结构：将源代码、测试文件、文档和脚本分类到不同目录
```

## 推送到远程仓库

### 方法 1: 使用 HTTPS（需要认证）

如果使用 HTTPS，需要配置认证：

```bash
# 推送代码
git push mdConverter master
```

如果提示需要用户名和密码，可以使用以下方式：

1. **使用 Personal Access Token**（推荐）
   - 在 GitHub 设置中生成 Personal Access Token
   - 使用 token 作为密码

2. **配置 Git Credential Helper**
   ```bash
   git config --global credential.helper osxkeychain  # macOS
   # 或
   git config --global credential.helper store        # 保存到文件
   ```

### 方法 2: 使用 SSH（推荐）

如果已配置 SSH 密钥，可以改用 SSH URL：

```bash
# 更改远程仓库 URL 为 SSH
git remote set-url mdConverter git@github.com:ZHZ21/mdConverter.git

# 推送代码
git push mdConverter master
```

### 方法 3: 使用 GitHub CLI

如果安装了 GitHub CLI：

```bash
gh auth login
git push mdConverter master
```

## 检查状态

```bash
# 查看提交历史
git log --oneline -5

# 查看远程仓库
git remote -v

# 查看状态
git status
```

## 当前远程仓库

- **名称**: mdConverter
- **URL**: https://github.com/ZHZ21/mdConverter.git

## 注意事项

1. 确保已配置 Git 用户信息：
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "your.email@example.com"
   ```

2. `.gitignore` 文件已创建，会排除：
   - Python 缓存文件
   - 输出文件（.docx, .xlsx, .pdf）
   - 依赖包目录
   - IDE 配置文件

3. 如果推送失败，检查网络连接和认证信息。

