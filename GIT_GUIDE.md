# 📚 GitHub提交指南

## 🎮 猜数字游戏项目文件

你已经有了以下文件：
1. `guess_number_game.py` - 主游戏文件
2. `README.md` - 项目说明文档
3. `requirements.txt` - 依赖文件
4. `test_game.py` - 测试脚本（可选）
5. `GIT_GUIDE.md` - 本指南

## 🚀 如何提交到GitHub

### 方法一：通过GitHub网页界面（最简单）

1. **登录GitHub**：访问 https://github.com
2. **创建新仓库**：
   - 点击右上角 "+" → "New repository"
   - 仓库名：`guess-number-game`（或其他你喜欢的名字）
   - 描述：`一个用Python编写的猜数字小游戏`
   - 选择"Public"（公开）
   - 不要勾选"Initialize this repository with a README"
   - 点击"Create repository"

3. **上传文件**：
   - 在新建的仓库页面，点击"uploading an existing file"
   - 将上面列出的5个文件拖拽到上传区域
   - 填写提交信息：`Initial commit: 猜数字游戏`
   - 点击"Commit changes"

### 方法二：通过Git命令行（推荐）

如果你已经安装了Git：

```bash
# 1. 初始化Git仓库
git init

# 2. 添加所有文件
git add .

# 3. 提交更改
git commit -m "Initial commit: 猜数字游戏"

# 4. 连接到GitHub远程仓库（先创建空仓库）
git remote add origin https://github.com/你的用户名/guess-number-game.git

# 5. 推送到GitHub
git branch -M main
git push -u origin main
```

### 方法三：通过GitHub Desktop

1. 下载并安装GitHub Desktop
2. 点击"File" → "Add Local Repository"
3. 选择项目文件夹
4. 填写提交信息并提交
5. 点击"Publish repository"推送到GitHub

## 🔧 Git常用命令

```bash
# 查看状态
git status

# 查看提交历史
git log --oneline

# 添加单个文件
git add guess_number_game.py

# 提交更改
git commit -m "修复了XX问题"

# 推送到远程
git push

# 从远程拉取更新
git pull

# 创建新分支
git branch feature/new-feature
git checkout feature/new-feature
```

## 📁 项目结构建议

```
guess-number-game/
├── .gitignore          # Git忽略文件
├── LICENSE             # 许可证文件（可选）
├── README.md           # 项目说明
├── requirements.txt    # 依赖文件
├── guess_number_game.py # 主游戏文件
├── test_game.py        # 测试脚本
├── docs/               # 文档目录（可选）
│   └── tutorial.md     # 教程文档
└── examples/           # 示例目录（可选）
    └── advanced.py     # 高级版本
```

## 🎯 最佳实践

1. **有意义的提交信息**：
   - ❌ `update`
   - ✅ `修复输入验证错误`
   - ✅ `添加难度选择功能`

2. **定期提交**：
   - 完成一个功能就提交一次
   - 不要积累太多更改

3. **使用分支**：
   - `main`分支：稳定版本
   - `develop`分支：开发版本
   - 功能分支：`feature/xxx`

4. **编写清晰的README**：
   - 项目介绍
   - 安装说明
   - 使用示例
   - 贡献指南

## 🆘 常见问题

### Q: 第一次使用Git需要配置什么？
```bash
# 设置用户名和邮箱
git config --global user.name "你的名字"
git config --global user.email "你的邮箱"

# 查看配置
git config --list
```

### Q: 如何忽略不需要提交的文件？
创建`.gitignore`文件：
```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
.venv/

# 系统文件
.DS_Store
Thumbs.db

# 编辑器
.vscode/
.idea/
*.swp
*.swo
```

### Q: 提交错了怎么办？
```bash
# 撤销上次提交（保留更改）
git reset --soft HEAD~1

# 撤销上次提交（丢弃更改）
git reset --hard HEAD~1

# 修改上次提交信息
git commit --amend -m "新的提交信息"
```

## 🎉 完成！

提交成功后，你的GitHub仓库地址会是：
`https://github.com/你的用户名/guess-number-game`

你可以分享这个链接给朋友，让他们也能玩你的游戏！

**祝你GitHub之旅顺利！** 🥔