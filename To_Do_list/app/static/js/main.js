// 等待页面加载完成
document.addEventListener('DOMContentLoaded', function () {
    console.log('✅ 页面加载完成，开始初始化...');

    // 初始化所有功能模块
    initFormConfirmations();  // 表单确认
    initAnimations();         // 动画效果
    initPriorityTips();       // 优先级提示
    initCharacterCounters();  // 字符计数
});