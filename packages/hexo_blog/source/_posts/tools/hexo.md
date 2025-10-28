---
title: hexo建站next配置
categories:
  - Hexo
tags:
  - Next主题
index_img: /img/cover/hexo.png
date: "2019-04-25 10:32:05"
abbrlink: 67bbe495
---

## 安装 hexo

### 安装 node.js

nodex 官方:https://nodejs.org/en/download

### 安装 hexo

hexo 官方:https://hexo.io/docs/

```bash
npm install -g hexo-cli
hexo init <folder>
cd <folder>
npm install
```

### 安装 next 主题

next 官方:https://theme-next.js.org/docs/getting-started/

```bash
cd hexo-site
git clone https://github.com/next-theme/hexo-theme-next themes/next
```

4.增加自定义配置

在项目根目录复制一份自定义配置文件,hexo 默认会合并配置:https://theme-next.js.org/docs/getting-started/configuration

```bash
# npm 安装使用以下命令
cp node_modules/hexo-theme-next/_config.yml _config.next.yml
# git clone 使用以下命令
cp themes/next/_config.yml _config.next.yml
```

### 创建目录

```yaml
#分类
hexo new page "categories"
#标签
hexo new page "tags"
#关于
hexo new page "about"
```

站点配置

```yaml
---
title: "关于站点"
date: 2019-03-20 10:32:05
type: "about"
comments: false
---
```

标签配置

```yaml
---
title: "标签"
date: 2019-03-20 10:32:05
type: "tags"
comments: false
---
```

分类配置

```yaml
---
title: "分类"
date: 2019-03-20 10:32:05
type: "categories"
comments: false
---
```

生活记事

```yaml
---
title: "生活"
date: 2019-03-20 10:32:05
type: "life"
comments: false
---
```

## 上传 github

注册仓库

配置仓库

```yaml
deploy:
  type: "git"
  repo:
    GitHub: https://github.com/yourname/yourname.github.io.git
  branch: master
```

上传代码

```yaml
npm install hexo-deployer-git --save
```

## 常用配置

### 代码样式

```yaml
codeblock:
  # Code Highlight theme
  # All available themes: https://theme-next.js.org/highlight/
  theme:
    light: atom-one-dark-reasonable
    dark: atom-one-dark-reasonable
  prism:
    light: prism
    dark: prism-dark
  # Add copy button on codeblock
  copy_button:
    enable: true
    # 配置样式风格为 mac
    style: mac
  # 折叠代码块
  fold:
    enable: true
    height: 500
```

### 底部配置

```yaml
footer:
  since: 2019
  icon:
    name: fa fa-heart
    animated: false
    color: "#ff0000"
  copyright: 隆海
  powered: true

  # Beian ICP and gongan information for Chinese users. See: https://beian.miit.gov.cn, http://www.beian.gov.cn
  beian:
    enable: true
    icp: "蜀ICP备20013430号"
    gongan_id: 50009802001869
    gongan_num: "渝公网安备50009802001869号"
    # The icon for gongan beian. See: http://www.beian.gov.cn/portal/download
    gongan_icon_url: "/images/ga.png"
```

### 进度条

```yaml
# 进度条
reading_progress:
  enable: true
  # Available values: left | right
  start_at: left
  # Available values: top | bottom
  position: top
  reversed: false
  color: "#37c6c0"
  height: 3px
```

## 插件配置

### hexo-word-counter

Hexo 字数统计器:**https://github.com/next-theme/hexo-word-counter#hexo-word-counter**

安装

```bash
npm install hexo-word-counter
hexo clean
```

next 主题集成配置

```bash
# 文章字数显示设置
# Dependencies: https://github.com/next-theme/hexo-word-counter
symbols_count_time:
  separated_meta: true
  item_text_total: true
```

### hexo-generator-searchdb

文本字数阅读时长: https://github.com/next-theme/hexo-word-counter

安装 hexo-generator-searchdb

```bash
npm install hexo-generator-searchdb --save
```

\_config.next.yml 增加配置

```bash
# 本地搜索
search:
  path: search.xml
  field: post
  format: html
  limit: 100
```

path：索引文件的路径，相对于站点根目录
field：搜索范围，默认是 post，还可以选择 page、all，设置成 all 表示搜索所有页面
limit：限制搜索的条目数
然后修改主题配置文件`__config.yml`

```bash
# Local Search
# Dependencies: https://github.com/next-theme/hexo-generator-searchdb
local_search:
  enable: true
  # If auto, trigger search by changing input.
  # If manual, trigger search by pressing enter key or search button.
  trigger: auto
  # Show top n results per article, show all results by setting to -1
  top_n_per_article: 1
  # Unescape html strings to the readable one.
  unescape: false
  # Preload the search data when the page loads.
  preload: false
```

### seo 收录

安装百度和 Google 的站点地图生成插件：

```bash
npm install hexo-generator-baidu-sitemap --save
npm install hexo-generator-sitemap --save
```

然后来到站点目录配置文件\_config.yml，在下面添加：sitemap:

```bash
# 站点地图
sitemap:
  path: sitemap.xml
baidusitemap:
  path: baidusitemap.xml
```

然后重新推送到服务器，在访问如下 URL:

```bash
https://你的域名/sitemap.xml
https://你的域名/baidusitemap.xml
```

### url 持久化

我们可以发现 hexo 默认生成的文章地址路径是 【网站名称／年／月／日／文章名称】。

这种链接对搜索爬虫是很不友好的，第一它的 url 结构超过了三层，太深了。
下面我推荐一种方式：安装 hexo-abbrlink

```bash
npm install hexo-abbrlink --save
```

### 实时更新

```bash
npm install hexo-browsersync --save
```
