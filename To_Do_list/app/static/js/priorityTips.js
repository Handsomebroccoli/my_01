// 优先级提示功能
function initPriorityTips() {
    console.log('🔄 初始化优先级提示...');

    const prioritySelect = document.getElementById('priority');

    if (!prioritySelect) {
        console.log('⚠️ 未找到优先级选择框');
        return;
    }

    // 初始显示一次提示
    showPriorityTip(prioritySelect.value);

    // 监听选择变化
    prioritySelect.addEventListener('change', function() {
        showPriorityTip(this.value);
    });

    console.log('✅ 优先级提示功能已启用');
}

// 显示优先级提示
function showPriorityTip(value) {
    const messages = {
        'high': { text: '高优先级：需要尽快处理', color: '#ff4444' },
        'medium': { text: '中优先级：正常处理', color: '#ff9800' },
        'low': { text: '低优先级：可稍后处理', color: '#4CAF50' }
    };

    const { text, color } = messages[value] || messages.medium;
    showTip(text, color);
}

// 显示提示
function showTip(message, color) {
    // 移除旧的提示
    const oldTip = document.getElementById('priority-tip');
    if (oldTip) oldTip.remove();

    // 创建新提示
    const tip = document.createElement('div');
    tip.id = 'priority-tip';
    tip.style.cssText = `
        padding: 10px;
        margin: 10px 0;
        border-radius: 5px;
        background: ${color}20;
        border-left: 4px solid ${color};
        color: ${color};
        font-weight: bold;
    `;
    tip.textContent = message;

    // 插入到优先级选择框后面
    const prioritySelect = document.getElementById('priority');
    if (prioritySelect) {
        prioritySelect.parentNode.insertBefore(tip, prioritySelect.nextSibling);
    }
}