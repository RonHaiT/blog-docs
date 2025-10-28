# 小程序遮罩

```html
  <!-- 抖音遮罩层 -->
  <view class="mask" wx:if="{{isshowMask}}">
    <view class="box-dy" bindtap="copyDouyin">
      <image class="dy-bg" src="../../images/detail/pythl.png"></image>
    </view>
  </view>
```

```css
/* 抖音遮罩层 */
.mask {
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, .7);
  position: fixed;
  top: 0;
  bottom: 0;
  z-index: 99998;
}

.box-dy {
  width: 100vw;
  height: 900rpx;
  position: absolute;
  bottom: 120rpx;
}

.dy-bg {
  width: 100%;
  height: 100%;
}
```

```javascript
 //复制抖音号
  copyDouyin() {
    wx.setClipboardData({
      data: this.data.pwdDouyin,
      success(res) {
        wx.showToast({
          title: '抖音口令已复制',
          icon: 'success',
          duration: 2000
        })
      }
    })

    this.setData({
      isshowMask: false
    })
  },
```

# PC遮罩

`vue代码`

```vue
<!-- 视频遮罩层 -->
<section class="home">
    <div class="mask" v-if="isshowMask==true">
        <div class="box-video">
            <video autoplay  muted src="https://storage.linkvvc.cn/xpfvideo.mp4" controls width="1280px" height="720px">				</video>
            <div class="close"  @click="closeVideo">
                <img :src="require('../assets/images/pc/icon-close.svg')" alt="" />
            </div>
        </div>
    </div>
    <div>
        正常显示内容
    </div>
</section>
```

`css代码`

```less
 // 视频播放
  .mask {
    width: 100%;
    height: 100vh;
    background-color: rgba(0, 0, 0, 0.5);
    z-index: 9998;
    position: fixed;
    .box-video {
      margin: 120px auto 0;
      width: 1280px;
      height: 720px;
      // background-color: white;
      opacity: 1;
      position: relative;
      box-sizing: border-box;
      .close {
        cursor: pointer;
        position: absolute;
        top: 0;
        right: -40px;
        background-size: auto;
        background-repeat: no-repeat;
        background-position: top left;
        img {
          width: 30px;
        }
      }
      & .close:hover{
        opacity: 0.8;
      }
    }
  }
```

`JavaScript代码`

```javascript
<script>
 
 export default {
  data() {
    return {
      isshowMask: false, //视频遮罩显示
    }
  },
  mounted() {
    this.initMap();
  },
  methods: {
    // 关闭蒙版
    closeVideo() {
      this.isshowMask = false;
    },
    //打开视频蒙版
    playVideo() {
      this.isshowMask = true;
      console.log("播放视频");
    },
  },
}
</script>
```

