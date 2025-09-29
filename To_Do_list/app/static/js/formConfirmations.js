// 表单提交确认功能
function initFormConfirmations() {
    console.log('🔄 初始化表单确认...');

    const deleteForms = document.querySelectorAll('form[action*="delete"]');

    if (deleteForms.length === 0) {
        console.log('⚠️ 未找到删除表单');
        return;
    }

    deleteForms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const todoName = this.closest('.todo-item').querySelector('h3').textContent;

            if (!confirm(`⚠️ 确定要删除"${todoName}"吗？此操作不可撤销！`)) {
                e.preventDefault(); // 阻止表单提交
                console.log('用户取消了删除操作');
            } else {
                console.log('用户确认删除操作');
            }
        });
    });

    console.log(`✅ 已为 ${deleteForms.length} 个删除表单添加确认功能`);
}