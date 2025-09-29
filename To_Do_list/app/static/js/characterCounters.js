// 字符计数功能
function initCharacterCounters() {
    console.log('🔄 初始化字符计数...');

    setupCounter('name', 50);    // 名称最多50字符
    setupCounter('content', 200); // 内容最多200字符
}

// 设置字符计数器
function setupCounter(fieldId, maxLength) {
    const input = document.getElementById(fieldId);

    if (!input) {
        console.log(`⚠️ 未找到输入框: ${fieldId}`);
        return;
    }

    createCounter(input, maxLength);
    console.log(`✅ 已为 ${fieldId} 字段添加字符计数`);
}

// 创建计数器
function createCounter(input, maxLength) {
    // 创建计数器显示元素
    const counter = document.createElement('div');
    counter.className = 'char-counter';
    counter.style.cssText = `
        font-size: 12px;
        color: #666;
        text-align: right;
        margin-top: 5px;
    `;

    input.parentNode.appendChild(counter);

    // 更新计数器显示
    const updateCounter = debounce(function() {
        const length = input.value.length;
        counter.textContent = `${length}/${maxLength}`;

        if (length > maxLength) {
            counter.style.color = '#ff4444';
            counter.textContent += ' ⚠️ 超出限制';
        } else if (length > maxLength * 0.8) {
            counter.style.color = '#ff9800';
        } else {
            counter.style.color = '#666';
        }
    }, 100);

    // 监听输入事件
    input.addEventListener('input', updateCounter);
    updateCounter(); // 初始化显示
}