document.addEventListener("DOMContentLoaded", function () {
  const menu = document.getElementById("menu");
  const menuBtn = document.getElementById("menuBtn");

  // 监听菜单按钮的点击事件
  menuBtn.addEventListener("click", function () {
    // 切换菜单按钮的状态
    menu.classList.toggle("active");
    menuBtn.classList.toggle("active");

    // 获取 <body> 元素
    const body = document.querySelector("body");

    // 如果菜单是打开状态，则禁止页面滚动
    if (navLinks.classList.contains("active")) {
      body.style.overflow = "hidden"; // 禁止滚动
    } else {
      body.style.overflow = "auto"; // 允许滚动
    }
  });
});
