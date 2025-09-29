// 动画效果功能
function initAnimations() {
    console.log('🔄 初始化动画效果...');

    animateTodoItems();
    addButtonHoverEffects();
}

// 待办事项渐入动画
function animateTodoItems() {
    const todoItems = document.querySelectorAll('.todo-item');

    if (todoItems.length === 0) {
        console.log('⚠️ 未找到待办事项');
        return;
    }

    todoItems.forEach((item, index) => {
        item.style.opacity = '0';
        item.style.transform = 'translateY(20px)';

        setTimeout(() => {
            item.style.transition = 'all 0.5s ease';
            item.style.opacity = '1';
            item.style.transform = 'translateY(0)';
        }, index * 100);
    });

    console.log(`✅ 已为 ${todoItems.length} 个待办项添加动画`);
}

// 按钮悬停效果
function addButtonHoverEffects() {
    const buttons = document.querySelectorAll('.btn');

    buttons.forEach(btn => {
        btn.addEventListener('mouseenter', function() {
            this.style.transform = 'scale(1.05)';
            this.style.transition = 'transform 0.2s ease';
        });

        btn.addEventListener('mouseleave', function() {
            this.style.transform = 'scale(1)';
        });
    });

    console.log(`✅ 已为 ${buttons.length} 个按钮添加悬停效果`);
}