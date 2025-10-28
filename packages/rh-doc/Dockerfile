# 构建阶段
FROM node:18 AS build

# 设置工作目录
WORKDIR /app

# 拷贝项目文件
COPY package.json package-lock.json /app/

# 安装依赖
RUN npm install

# 拷贝整个项目
COPY . /app/

# 构建项目，生成静态文件
RUN npm run build
