# 安装

## WINDOWS安装

分别安装`wheel` `pywin32` `twisted ` `scrapy`

```python
pip install wheel
pip install twisted
pip install pywin32
pip install scrapy
```

## MAC/LINUX安装

```py
pip install scrapy
```



# 创建项目

## 创建工程项目

```python
scrapy startproject firstBlood
```

## 创建爬虫项目

```python
# scrapy genspider spiderName  url
scrapy genspider first www.xxx.com
```

## 执行工程项目

```python
# scrapy crawl spiderName 
# scrapy crawl first --nolog输出不显示日志,如果设置了报错也不会显示，一般不用，用下面的方式
# settings.py设置LOG_LEVEL='ERROR' 设置了报错会显示，其它类型不显示
scrapy crawl first
```

# 持久化存储

## 基于终端指令



## 基于管道(常用)

