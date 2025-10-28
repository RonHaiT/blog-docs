# 获取元素

```javascript
 //1.获取元素
<canvas id="myCanvas" class=""></canvas>
let myCanvas = document.getElementById("myCanvas");
let CanvasW = window.innerWidth;
let CanvasH = window.innerHeight;
myCanvas.width = CanvasW;
myCanvas.height = CanvasH;
```

# 获取上下文对象

```javascript
//2.获取画笔,上下文对象
const ctx = myCanvas.getContext("2d");
```

# 画线

```javascript
//开启新路径,并且结束上一次路径
ctx.beginPath();
//路径起点
ctx.moveTo(100, 100);
//画点,第一次可以当moveTo使用
ctx.lineTo(200, 300);
ctx.lineTo(700, 300);
//闭合路径
ctx.closePath();

//搭边颜色
ctx.strokeStyle = "green";
//描边宽度
ctx.lineWidth = 10;
//描边路径
ctx.stroke();

//填充颜色
ctx.fillStyle = "blue";
//填充路径,能填充的路径要有包裹区域
ctx.fill();

//描边和填充可以同时使用,描边是路径两边描边,填充是内部填充
```

## 设置终端样式

路径的起点和终点样式

```javascript
ctx.strokeStyle = "red";
ctx.lineWidth = 10;
ctx.beginPath();
ctx.moveTo(100, 200);
ctx.lineTo(300, 200);
//设置终端样式,路径的起点和终点
ctx.lineCap = "round";
ctx.stroke();

ctx.beginPath();
ctx.moveTo(100, 300);
ctx.lineTo(300, 300);
ctx.lineCap = "butt";
ctx.stroke();

ctx.beginPath();
ctx.moveTo(100, 500);
ctx.lineTo(300, 500);
ctx.lineCap = "square";
ctx.stroke();

ctx.beginPath();
ctx.moveTo(400, 100);
ctx.lineTo(560, 200);
ctx.lineTo(560, 400);
ctx.lineJoin = "miter";
ctx.stroke();
```



# 画矩形

## 画矩形路径

参数介绍:x,y,宽,高

同样可以使用ctx.fill()填充,ctx.stroke()描边

```javascript
ctx.beginPath();
ctx.rect(20, 20, 100, 100);
ctx.strokeStyle = "green";
ctx.lineWidth = 10;
ctx.stroke();

ctx.beginPath();
ctx.rect(200, 20, 100, 100);
ctx.fillStyle = "red";
ctx.fill();
```

## 快速矩形工具

```javascript
ctx.lineWidth = 10;
ctx.strokeStyle = "red";
ctx.fillStyle = "green";
//快速描边矩形,不需要开户路径

ctx.strokeRect(100, 200, 300, 300);
//快速填充矩形,不需要开户路径
ctx.fillRect(500, 200, 300, 300);
//清空画布,矩形方式清空,参数跟矩形一样
ctx.clearRect(0, 0, 300, 300);
//画面清空
ctx.clearRect(0, 0, myCanvas.width, myCanvas.height);
//注意,清空和新建同样的参数,有描边的外溢的无法清除
```

# 签名板

html

```html
<canvas id="myCanvas" class=""></canvas>
    <button class="btn">清空</button>
```

css

```css
* {
  padding: 0;
  margin: 0;
}
canvas,
button {
  display: block;
  margin: 10px auto 0;
  background-color: #ccc;
}
```

javascript

````javascript
      //1.获取元素
      let myCanvas = document.getElementById("myCanvas");
      let CanvasW = window.innerWidth;
      let CanvasH = window.innerHeight;
      myCanvas.width = 400;
      myCanvas.height = 300;
      //2.获取画笔,上下文对象
      const ctx = myCanvas.getContext("2d");
      ctx.lineWidth = 2;
      // ctx.strokeStyle = "red";

      //鼠标按下事件
      document.onmousedown = function (event) {
        // console.log("screenX", event.screenX, event.screenY);
        // console.log("clientX", event.clientX, event.clientY);
        // console.log("pageX", event.pageX, event.pageY);
        // console.log("offsetX", event.offsetX, event.offsetY);
        ctx.beginPath();
        ctx.moveTo(
          event.clientX - myCanvas.offsetLeft,
          event.clientY - myCanvas.offsetTop
        );
        //鼠标移动事件
        document.onmousemove = function (event) {
          ctx.lineTo(
            event.clientX - myCanvas.offsetLeft,
            event.clientY - myCanvas.offsetTop
          );
          ctx.stroke();
        };
      };
      document.onmouseup = function () {
        document.onmousemove = null;
      };
      let btn = document.getElementsByClassName("btn")[0];
      btn.onclick = function () {
        ctx.clearRect(0, 0, CanvasW, CanvasH);
      };
````

# 画圆

`ctx.arc(200,200,100,0,360/)`圆心(x,y),半径,

```javascript
//绘制圆
ctx.beginPath();
ctx.arc(200, 200, 100, 0, Math.PI * 2);
ctx.stroke();

ctx.beginPath();
//x,y,半径,(30 / 180) * Math.PI起始点,结束点 ,Math.PI是180度
ctx.arc(500, 200, 100, (30 / 180) * Math.PI, Math.PI);
ctx.strokeStyle = "red";
ctx.stroke();

ctx.beginPath();
//x,y,半径,(30 / 180) * Math.PI起始点,结束点 ,true 反方向,逆时针
ctx.arc(200, 500, 100, (30 / 180) * Math.PI, Math.PI, true);
ctx.strokeStyle = "red";
ctx.stroke();

//半圆
ctx.beginPath();
//x,y,半径,(30 / 180) * Math.PI起始点,结束点 ,true 反方向,逆时针
ctx.arc(500, 500, 100, (0 / 180) * Math.PI, Math.PI);
ctx.strokeStyle = "red";
ctx.stroke();
```

画圆角

```javascript
//绘制直角路径
ctx.beginPath();
ctx.moveTo(100, 200);
ctx.lineTo(300, 200);
ctx.lineTo(300, 400);
ctx.strokeStyle = "red";
ctx.lineWidth = 2;
ctx.stroke();

//绘制圆角路径
ctx.beginPath();
ctx.moveTo(200, 200);
ctx.arcTo(300, 200, 300, 300, 100);
ctx.arcTo(400, 500, 500, 300, 100);
ctx.strokeStyle = "green";
ctx.stroke();
```

# 封装画圆角矩形

```javascript
//圆角矩形
function radiusRect(
ctx,
 x,
 y,
 width,
 height,
 radius = 0,
 strokeColor = "#000",
 strokeWidth = 2,
 fillColor = "transparent"
) {
  //开启路径
  ctx.beginPath();

  //绘制圆角矩形
  ctx.lineTo(x + radius, y);
  ctx.arcTo(x + width, y, x + width, y + radius, radius);
  ctx.arcTo(
    x + width,
    y + height,
    x + width - radius,
    y + height,
    radius
  );
  ctx.arcTo(x, y + height, x, y + height - radius, radius);
  ctx.arcTo(x, y, x + radius, y, radius);

  //闭合路径
  ctx.closePath();
  ctx.strokeStyle = strokeColor;
  ctx.lineWidth = strokeWidth;
  ctx.fillStyle = fillColor;

  ctx.fill();
  ctx.stroke();
}
//绘制矩形
radiusRect(ctx, 100, 100, 300, 700, 50, "red", 6);
```

## 文字

```javascript
//设置字体 符合CSS font 语法的DOMString 字符串。默认字体是 10px sans-serif。
ctx.font = " bold 48px serif";
//字体显示方式"left" || "right" || "center" || "start" || "end";
ctx.textAlign = "center";
//文本方向的属性。"ltr" || "rtl" || "inherit";
ctx.direction = "ltr";
//写文字
ctx.fillText("hello world", 350, 350);
//镂空文字
ctx.strokeStyle = "red";
ctx.strokeText("你好啊", 150, 150);
```

旋转动画

```javascript
ctx.beginPath();

//设置中心点在正中
ctx.translate(400, 300);

setInterval(() => {
  //清除画布
  ctx.clearRect(0 - 400, -300, 800, 600);

  //旋转
  ctx.rotate((-5 / 180) * Math.PI);

  //绘制矩形
  ctx.fillRect(-50, -50, 100, 100);
}, 30);
```

# uniapp画canvas

```javascript
<template>
	<view class="page">
		<view class="canvas_main">
			<canvas :style="{ width: canvasW + 'px', height: canvasH + 'px' }" canvas-id="myCanvas" id="myCanvas"
				@error="canvasIdErrorCallback"></canvas>
		</view>
		<view class="content">
			<view class="item">
				<view class="bacImg">
					<u-image width="100%" height="1056upx" :fade="false" src="../../static/certificate.png" />
					<view class="item_del">
						<view class="del_content">
							<view class="name" style="font-size: 32upx;">产品数据</view>
							<view class="name">藏品名称：{{certificateData.productName}}</view>
							<view class="name">哈希值：
								<u--text wordWrap="anywhere" :text="certificateData.productNftContractAddress" />
							</view>
							<view class="name">创作者：{{certificateData.artistName}}</view>
							<view class="name">发行方：{{certificateData.issuer}}</view>
							<view class="name">收藏者：{{certificateData.userName}}</view>
							<view class="name">作品介绍：
								<u--text wordWrap="break-word" size="14" style="padding-top: 10upx;"
									:text="certificateData.remark" />
							</view>

						</view>
					</view>
				</view>
				<view class="share" @click="saveCertificate">
					<u-image width="64upx" shape="circle" height="64upx" :fade="false" src="../../static/down.png" />
					<view class="txt">下载证书</view>
					<view class="">
						<img :src="imgData" alt="">
					</view>
				</view>
			</view>
		</view>
	</view>
</template>

<script>
	import {
		pathToBase64,
		base64ToPath
	} from 'image-tools'
	export default {
		data() {
			return {
				certificateData: {},
				canvasW: 0,
				canvasH: 0,
				imgData: ""
			}
		},
		onReady() {


		},
		async onLoad(options) {
			this.certificateData = JSON.parse(decodeURIComponent(options.data))
			await this.getWidthHeight()

			var ctx = uni.createCanvasContext('myCanvas', this)
			ctx.save()
			ctx.beginPath()
			ctx.setFillStyle('rgba(225, 217, 204, 100)')

			ctx.fillRect(0, 0, this.canvasW, this.canvasH)
			//se机型
			let left = 30
			let top = 60

			// if (600 < this.canvasW > 500 && this.canvasH > 600) {
			// 	left = 200
			// 	top = 180
			// } else if (this.canvasW < 415 && this.canvasH > 800) {
			// 	top = 150
			// 	console.log("xr 12pro", left, top)
			// } else if (this.canvasW > 800 && this.canvasH > 800) {
			// 	left = 220
			// 	top = 220
			// }

			//绘制矩形
			this.radiusRect(ctx, left, top, this.canvasW - left * 2, this.canvasH - top * 2, 20,
				"rgba(225, 217, 204, 100)", 0, "rgba(244, 240, 233, 100)");

			ctx.drawImage("../../static/certificate.png", left + 20, top + 20, this.canvasW - left * 2 - 20 * 2, this
				.canvasH - top * 2 - 20 * 2)
			ctx.restore()
			ctx.font = 'bold 16px cursive'
			ctx.fillText('产品数据', left + 45, top + 110)
			ctx.restore()
			ctx.font = 'bold 13px cursive'
			ctx.fillText(`藏品名称：${this.certificateData.productName}`, left + 45, top + 110 + 22 * 1)
			ctx.restore()

			ctx.fillText('哈希值：', left + 45, top + 130 + 22 * 1)
			ctx.restore()

			this.canvasTextAutoLine(ctx, this.certificateData.productNftContractAddress, left*4*2,
				left + 45, top + 110 + 22 * 3)
			ctx.restore()

			ctx.fillText(`创作者：${this.certificateData.artistName}`, left + 45, top + 110 + 22 * 5)
			ctx.restore()

			ctx.fillText(`发行方：${this.certificateData.issuer}`, left + 45, top + 110 + 22 * 6)
			ctx.restore()
			ctx.fillText(`收藏者：${this.certificateData.userCode}`, left + 45, top + 110 + 22 * 7)
			ctx.restore()
			ctx.fillText(`作品介绍：`, left + 45, top + 110 + 22 * 8)
			ctx.restore()
			ctx.setFillStyle('rgba(102, 102, 102, 100)')
			//画作品介绍,最多100字
			let hello = "在汉字文化圈和海外华人社区中，中文也被称为汉文、华文。现代汉语（普通话）是世界上使用人数最多的语言。中文使用人数已达到十七亿以上。在中国，大陆使用简体汉字，港澳台地区使用繁体汉字。海外华人地区多使用"
			this.canvasTextAutoLine(ctx, hello, this.canvasW - left * 4.5,
				left + 45, top + 110 + 22 * 9)
			// this.canvasTextAutoLine(ctx, `${this.certificateData.remark?this.certificateData.remark:'无介绍'}`, this.canvasW - left * 3,
			// 		left + 45, top + 110 + 22 * 9)
			//画二维码
			ctx.restore()
			ctx.drawImage("../../static/ewm.png", left + 50, top + 440, 60, 60)
			ctx.restore()
			ctx.draw();

		},
		methods: {
			//保存证书
			saveCertificate() {
				console.log(this.canvasW, this.canvasH)
				// 生成图片
				uni.canvasToTempFilePath({
					x: 0,
					y: 0,
					width: this.canvasW,
					height: this.canvasH,
					destWidth: this.canvasW,
					destHeight: this.canvasH,
					canvasId: 'myCanvas',
					success: function(res) {
						// 在H5平台下，tempFilePath 为 base64
						let imgData = res.tempFilePath
						this.imgData = imgData
						let newImgData = imgData.replace(/^data:image\/png;base64,/, '')
						console.log(newImgData)
						// 保存到本地
						var raw = window.atob(newImgData);
						var rawLength = raw.length;
						var uInt8Array = new Uint8Array(rawLength);
						for (var i = 0; i < rawLength; ++i) {
							uInt8Array[i] = raw.charCodeAt(i);
						}
						var blob = new Blob([uInt8Array], {
							type: 'image/' + "png"
						});
						var aLink = document.createElement('a');
						var evt = document.createEvent("HTMLEvents");
						evt.initEvent("click", true, true);
						aLink.download = "证书";
						aLink.href = URL.createObjectURL(blob);
						aLink.click();

					}
				})
			},
			/*
			写文字
			str:要绘制的字符串
			canvas:canvas对象
			initX:绘制字符串起始x坐标
			initY:绘制字符串起始y坐标
			lineHeight:字行高
			*/
			canvasTextAutoLine(ctx, str, width, initX, initY, lineHeight = 22) {
				var lineWidth = 0;
				var canvasWidth = width;
				var lastSubStrIndex = 0;
				for (let i = 0; i < str.length; i++) {
					//字符的宽度
					lineWidth += ctx.measureText(str[i]).width;
					// console.log("num",lineWidth)
					if (lineWidth > canvasWidth - initX) {
						ctx.fillText(str.substring(lastSubStrIndex, i), initX, initY);
						initY += lineHeight;
						lineWidth = 0;
						lastSubStrIndex = i;
					}

					if (i == str.length - 1) {
						ctx.fillText(str.substring(lastSubStrIndex, i + 1), initX, initY);
					}
				}	
			},
			//画圆角矩形
			radiusRect(
				ctx,
				x,
				y,
				width,
				height,
				radius = 0,
				strokeColor = "#000",
				strokeWidth = 0,
				fillColor = "transparent",
			) {
				//开启路径
				ctx.beginPath();

				//绘制圆角矩形
				ctx.lineTo(x + radius, y);
				ctx.arcTo(x + width, y, x + width, y + radius, radius);
				ctx.arcTo(
					x + width,
					y + height,
					x + width - radius,
					y + height,
					radius
				);
				ctx.arcTo(x, y + height, x, y + height - radius, radius);
				ctx.arcTo(x, y, x + radius, y, radius);

				//闭合路径
				ctx.closePath();
				ctx.strokeStyle = strokeColor;
				ctx.lineWidth = strokeWidth;
				ctx.fillStyle = fillColor;

				ctx.fill();
				ctx.stroke();
			},
			//获取宽高
			async getWidthHeight() {
				let data = {}
				uni.getSystemInfo({
					success: function(res) {
						data = res
					}
				})
				this.canvasW = 375
				this.canvasH = 667

			},
			canvasIdErrorCallback: function(e) {
				console.error(e.detail.errMsg)
			}
		}
	}
</script>

<style lang="scss">
	page,
	.page {

		// background-color: #E1D9CC;
		.canvas_main {
			position: fixed;
			top: 0;
			left: 1000px;
		}

		.content {
			padding: 112upx 38upx;

			.item {
				background-color: #F4F0E9;
				border-radius: 40upx;
				padding: 32upx;

				.bacImg {
					height: 1056upx;
					position: relative;

					.item_del {
						position: absolute;
						left: 0;
						right: 0;
						top: 0;
						bottom: 0;

						.del_content {
							padding: 148upx 60upx 0 60upx;

							.name {
								color: rgba(16, 16, 16, 100);
								font-size: 28upx;
								padding-bottom: 16upx;
							}
						}
					}
				}

				.share {
					padding-top: 44upx;
					padding-bottom: 12upx;
					display: flex;
					flex-direction: row;
					align-items: center;

					.txt {
						color: rgba(16, 16, 16, 100);
						font-size: 28upx;
						padding-left: 34upx;
					}
				}
			}
		}
	}
</style>

```

