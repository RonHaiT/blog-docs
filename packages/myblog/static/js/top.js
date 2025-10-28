// 获取按钮和百分比元素
const scrollToTopBtn = document.getElementById('scrollToTopBtn');
const scrollPercentage = document.getElementById('scrollPercentage');

// 当用户向下滚动时，显示按钮和百分比
window.addEventListener('scroll', function () {
    // 获取文档高度和窗口高度
    const documentHeight = document.documentElement.scrollHeight;
    const windowHeight = window.innerHeight;
    const scrollPosition = window.scrollY;

    // 计算滚动进度
    const scrollPercentageValue = (scrollPosition / (documentHeight - windowHeight)) * 100;

    // 更新百分比文本
    scrollPercentage.textContent = Math.round(scrollPercentageValue) + '%';

    // 显示按钮和百分比
    if (scrollPercentageValue > 0) {
        scrollToTopBtn.style.display = 'flex'
    } else {
        scrollToTopBtn.style.display = 'none'
    }
});

// 点击按钮时，平滑滚动到页面顶部
scrollToTopBtn.addEventListener('click', function () {
    window.scrollTo({
        top: 0,
        behavior: 'smooth' // 平滑滚动效果
    });
});
