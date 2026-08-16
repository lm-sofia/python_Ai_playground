let sessions = [];
let currentSessionId = null;

function generateSessionName() {
    const now = new Date();
    const y = now.getFullYear();
    const m = String(now.getMonth() + 1).padStart(2, '0');
    const d = String(now.getDate()).padStart(2, '0');
    const hh = String(now.getHours()).padStart(2, '0');
    const mm = String(now.getMinutes()).padStart(2, '0');
    const ss = String(now.getSeconds()).padStart(2, '0');
    return `${y}-${m}-${d}_${hh}-${mm}-${ss}`;
}

function generateId() {
    return Date.now().toString(36) + Math.random().toString(36).substr(2);
}

//创建会话
async function createNewSession() {
    try {
        const response = await fetch('/api/session', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        const result = await response.json();
        if (result.code === 200) {
            const sessionId = result.data;
            const session = {
                id: sessionId,
                name: generateSessionName(),
                messages: []
            };
            sessions.unshift(session);
            currentSessionId = sessionId;
            renderGameList();
            renderChatHeader();
            clearChatMessages();
        } else {
            console.error('创建会话失败:', result.message);
        }
    } catch (e) {
        console.error('请求失败:', e);
    }
}

//切换会话，调用接口获取指定会话信息
async function switchSession(sessionId) {
    currentSessionId = sessionId;
    renderGameList();
    renderChatHeader();
    try {
        const response = await fetch(`/api/session/${sessionId}`, {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        const result = await response.json();
        if (result.code === 200) {
            const sessionData = result.data;
            //更新本地会话的消息列表
            const session = sessions.find(s => s.id === sessionId);
            if (session) {
                session.messages = sessionData.message || [];
            }
            renderMessages(sessionData.message || []);
        }
    } catch (e) {
        console.error('获取会话信息失败:', e);
    }
}

//删除会话，调用DELETE接口
async function deleteSession(sessionId) {
    try {
        const response = await fetch(`/api/session/${sessionId}`, {
            method: 'DELETE',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        const result = await response.json();
        if (result.code === 200) {
            //接口调用成功后，更新本地数据
            const index = sessions.findIndex(s => s.id === sessionId);
            if (index !== -1) {
                sessions.splice(index, 1);
            }
            if (currentSessionId === sessionId) {
                if (sessions.length > 0) {
                    await switchSession(sessions[0].id);
                } else {
                    currentSessionId = null;
                    renderGameList();
                    clearChatMessages();
                    showWelcomeMessage();
                    document.getElementById('sessionName').textContent = '会话名称: 无';
                }
            } else {
                renderGameList();
            }
        }
    } catch (e) {
        console.error('删除会话失败:', e);
    }
}

function getCurrentSession() {
    return sessions.find(s => s.id === currentSessionId);
}

function addMessage(role, content) {
    const session = getCurrentSession();
    if (!session) return;
    session.messages.push({ role, content });
    hideWelcomeMessage();
    renderOneMessage(role, content);
}

function renderGameList() {
    const listEl = document.getElementById('gameList');
    listEl.innerHTML = '';
    sessions.forEach(session => {
        const item = document.createElement('div');
        item.className = 'game-item' + (session.id === currentSessionId ? ' active' : '');
        item.innerHTML = `
            <span class="game-icon">🎮</span>
            <span class="game-name">${session.name}</span>
            <span class="delete-btn">✕</span>
        `;
        item.addEventListener('click', (e) => {
            if (e.target.classList.contains('delete-btn')) {
                deleteSession(session.id);
            } else {
                switchSession(session.id);
            }
        });
        listEl.appendChild(item);
    });
}

function renderChatHeader() {
    const session = getCurrentSession();
    const nameEl = document.getElementById('sessionName');
    if (session) {
        nameEl.textContent = `会话名称: ${session.name}`;
    } else {
        nameEl.textContent = '会话名称: 无';
    }
}

function clearChatMessages() {
    document.getElementById('chatMessages').innerHTML = '';
}

//显示欢迎提示（头像+文字居中）
function showWelcomeMessage() {
    const container = document.getElementById('chatMessages');
    const welcomeEl = document.createElement('div');
    welcomeEl.className = 'welcome-placeholder';
    welcomeEl.innerHTML = `
        <div class="avatar welcome-avatar">✨</div>
        <p class="welcome-text">开始汉字迷盒挑战吧~</p>
    `;
    container.appendChild(welcomeEl);
}

//隐藏欢迎提示
function hideWelcomeMessage() {
    const welcome = document.querySelector('.welcome-placeholder');
    if (welcome) welcome.remove();
}

function renderMessages(messages) {
    clearChatMessages();
    if (messages.length === 0) {
        showWelcomeMessage();
        return;
    }
    messages.forEach(msg => renderOneMessage(msg.role, msg.content, false));
    const container = document.getElementById('chatMessages');
    container.scrollTop = container.scrollHeight;
}

function renderOneMessage(role, content, scroll = true) {
    //后端存储的角色是assistant，前端统一用ai显示
    const displayRole = role === 'assistant' ? 'ai' : role;
    const container = document.getElementById('chatMessages');
    const msgEl = document.createElement('div');
    msgEl.className = 'message ' + displayRole;
    const avatarClass = displayRole === 'user' ? '😊' : '✨';
    msgEl.innerHTML = `
        ${displayRole === 'ai' ? `<div class="avatar ai">${avatarClass}</div>` : ''}
        <div class="message-bubble">${escapeHtml(content)}</div>
        ${displayRole === 'user' ? `<div class="avatar user">${avatarClass}</div>` : ''}
    `;
    container.appendChild(msgEl);
    if (scroll) {
        container.scrollTop = container.scrollHeight;
    }
}

function escapeHtml(str) {
    const div = document.createElement('div');
    div.textContent = str;
    return div.innerHTML;
}

async function sendMessage() {
    const input = document.getElementById('chatInput');
    const text = input.value.trim();
    if (!text) return;
    input.value = '';
    hideWelcomeMessage();
    if (!currentSessionId) {
        await createNewSession();
    }
    addMessage('user', text);
    processUserInput(text);
}

//显示AI加载占位消息（头像+等待动画）
function showLoadingMessage() {
    const container = document.getElementById('chatMessages');
    const msgEl = document.createElement('div');
    msgEl.className = 'message ai';
    msgEl.id = 'loading-message';
    msgEl.innerHTML = `
        <div class="avatar ai">✨</div>
        <div class="message-bubble loading-bubble">
            <span class="loading-dot"></span>
            <span class="loading-dot"></span>
            <span class="loading-dot"></span>
        </div>
    `;
    container.appendChild(msgEl);
    container.scrollTop = container.scrollHeight;
}

//替换加载消息为实际内容
function replaceLoadingMessage(content) {
    const loadingEl = document.getElementById('loading-message');
    if (loadingEl) {
        const bubble = loadingEl.querySelector('.message-bubble');
        bubble.classList.remove('loading-bubble');
        bubble.textContent = content;
        loadingEl.removeAttribute('id');
        const container = document.getElementById('chatMessages');
        container.scrollTop = container.scrollHeight;
    }
}

//开始对话，调用/api/chat接口
async function processUserInput(text) {
    if (!currentSessionId) {
        createNewSession();
        return;
    }
    showLoadingMessage();
    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                session_id: currentSessionId,
                message: text
            })
        });
        const result = await response.json();
        if (result.code === 200) {
            replaceLoadingMessage(result.data);
        } else {
            replaceLoadingMessage('出错了：' + result.message);
        }
    } catch (e) {
        console.error('请求失败:', e);
        replaceLoadingMessage('网络请求失败，请重试');
    }
}

//从接口加载会话列表
async function loadSessionsFromAPI() {
    try {
        const response = await fetch('/api/session', {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json'
            }
        });
        const result = await response.json();
        console.log('会话列表:', result)
        if (result.code === 200 && Array.isArray(result.data)) {
            sessions = result.data;
            renderGameList(); //渲染会话列表
            renderChatHeader();//更新会话框顶部会话名称
        }
    } catch (e) {
        console.error('加载会话列表失败:', e);
    }
}

document.addEventListener('DOMContentLoaded', () => {
    loadSessionsFromAPI();
    showWelcomeMessage();

    document.querySelector('.new-game-btn').addEventListener('click', async () => {
        await createNewSession();
        showWelcomeMessage();
    });
    document.getElementById('sendBtn').addEventListener('click', sendMessage);
    document.getElementById('chatInput').addEventListener('keydown', (e) => {
        if (e.key === 'Enter') sendMessage();
    });
});
