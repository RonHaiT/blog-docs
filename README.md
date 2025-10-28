# THL Docs Monorepo

基于 pnpm workspace 的文档系统 monorepo 项目。

## 📦 子项目

- `packages/astro-fuwari` - Astro 博客网站
- `packages/hexo_blog` - Hexo 博客
- `packages/myblog` - Django 博客项目 (Python)
- `packages/rh-doc` - RH 文档系统
- `packages/vuepress_doc` - VuePress 文档站点

## 🚀 快速开始

### 安装依赖

```bash
pnpm install
```

### 开发

```bash
# 运行所有子项目
pnpm dev

# 运行特定子项目
pnpm --filter astro-fuwari dev
pnpm --filter hexo_blog dev
pnpm --filter rh-doc dev
pnpm --filter vuepress_doc dev
```

### 构建

```bash
# 构建所有子项目
pnpm build

# 构建特定子项目
pnpm --filter astro-fuwari build
```

### 其他命令

```bash
# 代码检查
pnpm lint

# 清理构建产物
pnpm clean
```

## 📁 目录结构

```
.
├── packages/              # 子项目目录
│   ├── astro-fuwari/     # Astro 博客
│   ├── hexo_blog/        # Hexo 博客
│   ├── myblog/           # Django 博客 (Python)
│   ├── rh-doc/           # RH 文档
│   └── vuepress_doc/     # VuePress 文档
├── package.json          # 根级配置
├── pnpm-workspace.yaml   # pnpm 工作区配置
└── README.md
```

## 🔧 技术栈

- **包管理**: pnpm
- **前端框架**: Astro, Vue, Hexo
- **文档工具**: VuePress
