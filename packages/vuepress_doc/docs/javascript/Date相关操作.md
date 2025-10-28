## 日历相关计算

```js
//1.一个月的第一天是星期几
export function getFirstWeekDay(year, month) {
  const date = new Date(year, month - 1, 1);
  return date.getDay();
}

//2.本月的后一天是几号
export function getMonthDayCount(year, month) {
  const date = new Date(year, month, 0);
  return date.getDate();
}

//3.获取上一月显示天数
export function getLastMonthRestDays(year, month) {
  const days = getFirstWeekDay(year, month);
  let lastDate = getMonthDayCount(year, month - 1);
  const restDays = [];
  while (restDays.length < days) {
    restDays.unshift(lastDate--);
  }
  return restDays;
}

//4.获取下一月显示天数
export function getNextMonthRestDays(year, month) {
  const lastMonthRestDays = getFirstWeekDay(year, month);
  const currentMonthDayCount = getMonthDayCount(year, month);
  const nextMonthRestDayCount = 42 - (lastMonthRestDays + currentMonthDayCount);
  console.log(lastMonthRestDays, currentMonthDayCount, nextMonthRestDayCount);
  let restDays = [];
  for (let i = 1; i <= nextMonthRestDayCount; i++) {
    restDays.push(i);
  }
  return restDays;
}

//5.获取当前/指定时间的年月日
export function getDateInfo(timeStamp) {
  let date = timeStamp ? new Date(timeStamp) : new Date();
  return [date.getFullYear(), date.getMonth() + 1, date.getDate()];
}

//6.格式化日期格式
export function getFormatDate(year, month, date) {
  const dateArr = [year, month, date];
  for (let i = 1; i < dateArr.length; i++) {
    dateArr[i] < 10 && (dateArr[i] = "0" + dateArr[i]);
  }
  return dateArr.join("-");
}

```

## 时间相关转换

```js
export function countDown(counteDate) {
  var timestamp = parseInt(new Date(counteDate).getTime());
  let now = new Date().getTime();
  let gap = timestamp - now;
  let seconds = 1000;
  let minutes = seconds * 60;
  let hours = minutes * 60;
  let days = hours * 24;
  let d = Math.floor(gap / days);
  let h = Math.floor((gap % days) / hours);
  let m = Math.floor((gap % hours) / minutes);
  let s = Math.floor((gap % minutes) / seconds);
  // console.log(`距离2027年还有 ${d} 天 ${h} 小时 ${m} 分钟 ${s} 秒 `);
  if (d < 10) {
    d = "0" + d;
  } else {
    d = "" + d;
  }
  if (h < 10) {
    h = "0" + h;
  } else {
    h = "" + h;
  }
  if (m < 10) {
    m = "0" + m;
  } else {
    m = "" + m;
  }
  if (s < 10) {
    s = "0" + s;
  } else {
    s = "" + s;
  }
  let overTime = {
    day: d,
    hour: h,
    minute: m,
    second: s,
  };
  if (d > 0 || h > 0 || m > 0 || s > 0) {
    return overTime;
  } else {
    return false;
  }
}
//时间格式转下2022-10-11
export function changeDateStr(str) {
  let newstr = str.split("-").join("/");
  return newstr;
}
//时间戳转标准时间格式
export function filterTime(time) {
  const date = time ? new Date(time) : new Date();
  const Y = date.getFullYear();
  const M =
    date.getMonth() + 1 < 10
      ? "0" + (date.getMonth() + 1)
      : date.getMonth() + 1;
  const D = date.getDate();
  return `${Y}-${M}-${D}`;
}
//计算多少岁
export function howAge(birthday) {
  //现在的年月日
  const nowDate = new Date();
  const nowYear = nowDate.getFullYear();
  const nowMonth = nowDate.getMonth();
  const nowDay = nowDate.getDate();
  //出生年月日
  const lastDate = new Date(birthday);
  const lastYear = lastDate.getFullYear();
  const lastMonth = lastDate.getMonth();
  const lastDay = lastDate.getDate();
  let age = 0;
  if (nowMonth > lastMonth) {
    age = nowYear - lastYear;
  } else if (nowMonth == lastMonth && nowDay >= lastDay) {
    age = nowYear - lastYear;
  } else {
    age = nowYear - lastYear - 1;
  }
  return age;
}

/**
 *格式化当前日期
 * @returns
 * 0.是当前时间
 * 1.是近一周
 * 2.是近一个月
 * 3.近半年
 * 4.近一年
 */
export function getNowDate(num = 0) {
  var date = new Date();
  var nowDate = [];
  var nowTime = [];
  //近一年
  if (num == 4) {
    nowDate.push(date.getFullYear() - 1);
  } else {
    nowDate.push(date.getFullYear());
  }
  //近一个月
  if (num == 2) {
    nowDate.push(date.getMonth());
    //近半年
  } else if (num == 3) {
    nowDate.push(date.getMonth() - 5);
  } else {
    nowDate.push(date.getMonth() + 1);
  }
  //近一周
  if (num == 1) {
    var dateTime = new Date().getTime();
    dateTime = dateTime - 7 * 24 * 60 * 60 * 1000;
    date = new Date(dateTime);
    nowDate.push(date.getDate());
  } else {
    nowDate.push(date.getDate());
  }
  nowTime.push(date.getHours()); // 小时
  nowTime.push(date.getMinutes()); // 分钟
  nowTime.push(date.getSeconds()); // 秒
  return nowDate.join("-") + " " + nowTime.join(":");
}
```

## 计算月份的开始和结束时间

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>自动滚动同步</title>
    <link
            rel="stylesheet"
            href="https://cdnjs.cloudflare.com/ajax/libs/animate.css/4.1.1/animate.min.css"
    />
    <script src="https://cdn.bootcdn.net/ajax/libs/jquery/3.6.3/jquery.min.js"></script>

</head>
<body>

<script>


    function getCurrenMothFisrtEndDay(datetime) {
        const date = datetime ? new Date(datetime) : new Date()
        let startEndDate = {
            firstDay: "",
            lastDay: "",
        }
        let arr = []
        date.setDate(1) // 将当前时间的日期设置成第一天
        let year = date.getFullYear()// 得到当前年份
        let month = date.getMonth() + 1 // 得到当前月份（0-11月份，+1是当前月份）
        month = month > 10 ? month : '0' + month // 补零
        arr.push(year)
        arr.push(month)  // 得到当前月份
        let day = date.getDate() // 得到当前天数，实际是本月第一天，因为前面setDate(1) 设置过了
        arr.push(day)
        startEndDate.firstDay = arr.join('/')
        //第一种计算最后天
        // let nextMonthFirthDay = new Date(year, month, 1) // 下个月的第一天
        // let oneDay = 1000 * 60 * 60 * 24 // 一天的时间毫秒数
        // let endDay = new Date(nextMonthFirthDay - oneDay)
        // let lastDay = endDay.getDate() // 本月最后一天
        //第二种计算最后天
        let nextMonthFirthDay = new Date(year, month, 0) // 下个月的第一天
        let lastDay = nextMonthFirthDay.getDate() // 本月最后一天
        arr[3] = lastDay
        startEndDate.lastDay = arr.join('/')
        console.log(startEndDate)
        return startEndDate
    }

    getCurrenMothFisrtEndDay()
</script>
</body>
</html>
```

