## uniapp的坑

### swiper

组件名称swiper.vue 或者 Swiper.vue , 在传递数据的时候有可能图片就不见了。

- 改变图片的大小咱们要用rpx的单位。

- 本身swiper是有150px的默认高度，app中需要改变默认高度需要加入

```css
swiper{
			width:100%;
			height:400rpx;
}
```

### 文本样式

超出文本自动换行

```html
<view class="item_hs" style="text-align: center;">
  <u-text  wordWrap="anywhere" :text="orderDetailData.productTxId"></u-text>
</view>
```

### 隐藏滚动条

1. 隐藏全局滚动条，需要在pages.json的"app-plus"下设置一个属性："scrollIndicator":"none"
2. 隐藏scroll-view滚动条需要在App.vue中添加样式：

```css
::-webkit-scrollbar { 

  display: none; 

  width: 0 !important; 

  height: 0 !important; 

  -webkit-appearance: none; 

  background: transparent; 

}
```

### 动态加载页面

```html
	<!-- 滑动变化的页面 -->
		<swiper @change='onChangeTab' :current="topBarIndex" :style="'height:'+clientHeight+'px;'">
			<swiper-item v-for='(item,index) in topBar' :key='index'>
				<view class="home-data">
					<!-- 推荐页面 -->
					<IndexSwiper></IndexSwiper>
					<Recommend></Recommend>
					<Card cardTitle="猜你喜欢"></Card>
					<CommodityList></CommodityList>
				</view>
			</swiper-item>
		</swiper>
```

```vue
onReady() {
			let view = uni.createSelectorQuery().select(".home-data");
			view.boundingClientRect(data => {
			//获取父元素home-data的下面所有元素的高度.动态给swiper的高
				console.log(data.height);
				this.clientHeight = data.height;
			}).exec();
},
```

### 卡片放到最后一个判断不显示 

```vue
<block v-for="(k,i) in item.data" :key="i">
						<IndexSwiper v-if="k.type==='swiperList'" :dataList='k.data'></IndexSwiper>
						<template v-if="k.type==='recommendList'">
							<Recommend :dataList='k.data'></Recommend>
							<!-- 放到commondityList下面判断会显示不了 -->
							<Card cardTitle="猜你喜欢"></Card>
						</template>
						<CommodityList v-if="k.type==='commondityList'" :commodityList='k.data'>					</CommodityList>
</block>
```

### 修复获取高度

使用getSystemInfo获取可视区域高度，这里要注意ios、安卓、各种小程序表现形式不一样。

```js
onReady() {
			//计算swiper区域高度:总高度-状态栏高度-切换区域-navbar高度
			//动态计算样式的高度rpx转px:uni.upx2px(80)
			uni.getSystemInfo({
				success: (res) => {
					this.clientHeight = res.windowHeight - uni.upx2px(80) - this.getClientHeight();
				}
			})
},
```



```js
//最新的已经不包含,不需要以下判断
getClientHeight(){
				const res = uni.getSystemInfoSync();
				const system = res.platform;
				if( system ==='ios' ){
					return 44+res.statusBarHeight;
				}else if( system==='android' ){
					return 48+res.statusBarHeight;
				}else{
					return 0;
				}
				
}
```

## 配置项精选

uniapp[打包时按需引入](https://uniapp.dcloud.net.cn/collocation/manifest.html#mp-weixin)

```json
 "mp-weixin" : {
        "appid" : "wxdf19bf1d258cad1e",
        "setting" : {
            "urlCheck" : false,
            "es6" : true,
            "postcss" : true,
            "minified" : true
        },
		"lazyCodeLoading":"requiredComponents",//按需引入
        "usingComponents" : true
    },
```



[微信官方按需注入](https://developers.weixin.qq.com/miniprogram/dev/framework/ability/lazyload.html#%E7%94%A8%E6%97%B6%E6%B3%A8%E5%85%A5)

### 分享功能

[uniapp官方地址](https://uniapp.dcloud.net.cn/api/plugins/share.html#onshareappmessage)

[微信分享  地址](https://developers.weixin.qq.com/miniprogram/dev/framework/open-ability/share.html)

```javascript
onShareAppMessage(res){
    let title=this.examinPointDetailData.title
    if (res.from === 'button') {// 来自页面内分享按钮
        console.log(res.target)
    }
    return {
        title:title,
        path: `/activityArea/pages/trainhome/trainhome?programId=${this.params.programId}&id=${this.params.id}`
    }
},
```

### 定位开启

manifest.json源码视图中

```json
"mp-weixin": {
		"appid": "wxdf19bf1d258cad1e",
		"setting": {
			"urlCheck": false,
			"es6": true,
			"postcss": true,
			"minified": true
		},
		"usingComponents": true,
		"permission": {
			"scope.userLocation": {
				"desc": "你的位置信息将用于小程序位置接口的效果展示"
			}
		},
		"requiredPrivateInfos": [
			"getLocation"
		]
```

调用接口

```js
//定位
uni.getLocation({
					type: 'wgs84',
					success:  (res)=> {
						console.log(res);
						console.log('当前位置的经度：' + res.longitude);
							console.log('当前位置的纬度：' + res.latitude);
					},
					fail:(error)=>{
						console.log(error);
					}
});

//获取用户信息
uni.getUserInfo({
    provider: 'weixin',
    success:  (infoRes)=> {
      console.log(infoRes);
      this.name=infoRes.userInfo.nickName
      this.avatarUrl=infoRes.userInfo.avatarUrl
    }
 });
```

