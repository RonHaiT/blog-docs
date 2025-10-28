// 在页面加载完成后执行
document.addEventListener("DOMContentLoaded", function () {
    // 获取当前页面的标题
    var originalTitle = document.title;
    console.log(originalTitle);
    // 添加额外的提示信息
    var extraHint = " -  一个前端开发 | 摩托车旅行者的个人站点";

    // 修改标题，添加额外的提示信息
    document.title = originalTitle + extraHint;

    //技能进度条
    const skillItems = document.querySelectorAll(".skill-item");

    // 遍历每个技能项
    skillItems.forEach((item) => {
        const percent = item.getAttribute("data-percent");
        const color = item.getAttribute("data-color");
        const skillBar = item.querySelector(".skill");
        const spanText = skillBar.querySelector("span");

        // 设置进度条宽度和背景色
        skillBar.style.width = percent + "%";
        skillBar.style.backgroundColor = color;

        // 设置显示百分比文本
        spanText.textContent = percent + "%";
    });
});
