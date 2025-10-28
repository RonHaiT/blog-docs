## 安装

下载selenium模块`pip install selenium`

下载浏览器驱动，以`chorme`为例：[下载地址](http://chromedriver.storage.googleapis.com/index.html)

> 下载浏览器驱动版本和本地安装版本一致即可

## 常用方法

```python
# 引入模块
from selenium import webdriver
#实例化浏览器
bro = webdriver.Chrome("./chromedriver.exe")
# 1.发起请求
bro.get("https://www.taobao.com/")
# 2.查找标签
search_input=bro.find_element_by_id("q")
# 3.设置标签值
search_input.send_keys("冰墩墩")
btn_search=bro.find_element_by_css_selector('.btn-search')
# 4.点击搜索
btn_search.click()
bro.get("https://www.baidu.com")
# 5.返回
bro.back()
# 6.前进
bro.forward()
# 7.退出
bro.quit()
```

## `iframe`及拖拽元素

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains  # 导入动作链
from time import sleep

bro = webdriver.Chrome("./chromedriver.exe")
bro.get("https://www.runoob.com/try/try.php?filename=jqueryui-api-droppable")
bro.switch_to.frame("iframeResult")  # 切换标签的作用域
div = bro.find_elements(By.ID, "droppable")[0]  # 选择多个标签find_elements，选择第一个find_element
print(div)
# 实例化动作链
action = ActionChains(bro)
# 点击长按指定的标签
action.click_and_hold(div)
# 拖动标签
for i in range(5):
    # perform()立即执行动作链
    # move_by_offset()两个参数，x和y两个方向
    action.move_by_offset(10, 0).perform()
    sleep(0.3)

# 释放动作链
action.release()
# bro.quit()

```

## 模拟登录

```python
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains  # 导入动作链
from time import sleep

bro = webdriver.Chrome("./chromedriver.exe")
#发起请求，切换到登录的iframe，点击帐号密码登录
bro.get("https://qzone.qq.com/")
bro.switch_to.frame("login_frame")
a_tag=bro.find_element(By.ID,"switcher_plogin")
a_tag.click()

user_input=bro.find_element(By.ID,"u")
pwd_input=bro.find_element(By.ID,"p")
user_input.send_keys("帐号")
pwd_input.send_keys("密码")
btn=bro.find_element(By.ID,"login_button")
btn.click()

sleep(3)
bro.quit()
```

## 无厘头浏览器设置

```python
from selenium import webdriver
# 实现可视化界面的类
from selenium.webdriver.chrome.options import Options
# 规避被检测的类

from selenium.webdriver import ChromeOptions
from time import sleep

# 实现无厘头浏览器,谷歌（常用的还有phantomJs），无可视化的界面操作
chrome_options = Options()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--disable-gpu")
# 如何实现让selenium规避被检测到的风险
option=ChromeOptions()
# 避免浏览器检查到自动化
option.binary_location = "C:\Program Files\Google\Chrome\Application\chrome.exe"
option.add_experimental_option("excludeSwitches",["enable-automation"])

bro = webdriver.Chrome("./chromedriver.exe", chrome_options=chrome_options,options=option)
# 发起请求
bro.get("https://www.baidu.com")
print(bro.page_source)
sleep(2)
bro.quit()

```

