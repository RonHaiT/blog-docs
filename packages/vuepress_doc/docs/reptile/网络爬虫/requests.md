# requests安装

`requests`模块 ：`python`中原生的一款基于网络请求的模块，功能非常强大，简单便捷，效率极高。

安装命令

`pip install requests`

作用：

- 模拟浏览器发请求

# `requests`使用

指定`url`

发起请求

获取响应数据

持久化存储

# requests参数

## `url`

请求地址

## `params`

查询参数

## `headers`

`UA`伪装 User-Agent

### get示例

```python
import requests

if __name__ == '__main__':
    url = "https://www.sogou.com/web"
    kw = input("请输入搜索名称：")
    param = {
        'query': kw
    }
    headers = {
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/99.0.4844.84 Safari/537.36"
    }
    result = requests.get(url=url, params=param,
                          headers=headers)
    filename='./'+kw+'.html'
    with open(filename,'w',encoding='utf-8') as fb:
        fb.write(result.text)

```

### post示例

```python
import requests
import json
if __name__ == '__main__':
    url="https://fanyi.baidu.com/sug"
    headers = {
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/99.0.4844.84 Safari/537.36"
    }
    kw=input("输入关键字：")
    data={
        "kw":kw
    }
    responese=requests.post(url=url,data=data,headers=headers)
    result=responese.json()
    # dic_obj=json.dumps(result,ensure_ascii=False,indent=4,sort_keys=True)
    # print(type(dic_obj),dic_obj)
    # print(dic_obj["data"])
    for i in result["data"]:
        print(i)
    print(result["data"])

```

### 肯德基地址

```python
import requests
import json


class Carwl1(object):
    def __init__(self):
        self.all_total = 1000
        self.pageIndex = 1
        self.pageSize = 10
        self.all_list = []

    def kendeji(self, city):
        url = "http://www.kfc.com.cn/kfccda/ashx/GetStoreList.ashx?op=keyword"
        headers = {
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/99.0.4844.84 Safari/537.36"
        }

        data = {
            "cname": '',
            "pid": '',
            "keyword": city,
            "pageIndex": self.pageIndex,
            "pageSize": self.pageSize
        }
        data_str = requests.post(url=url, data=data, headers=headers)
        dic_data = json.loads(data_str.text)
        self.all_total = dic_data["Table"][0]["rowcount"]
        data_list = dic_data["Table1"]
        return data_list

    def getAddr(self, city):
        data_list = self.kendeji(city)
        self.all_list = self.all_list + data_list
        while self.pageSize * self.pageIndex <= self.all_total:
            self.pageIndex += 1
            data_list = self.kendeji(city)
            self.all_list = self.all_list + data_list
        return self.all_list


if __name__ == '__main__':
    city = input("输入查询肯德基的城市名称：")
    kendeji = Carwl1()
    all_list=kendeji.getAddr(city)
    for i in all_list:
        # print(i)
        print(i["storeName"]+"餐厅")

```

