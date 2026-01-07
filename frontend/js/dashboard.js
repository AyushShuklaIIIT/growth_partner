document.addEventListener("DOMContentLoaded", async () => {
    
    try {
        const state = await api.getGameState();
        
        document.getElementById("dash-level").innerText = state.level;
        document.getElementById("dash-hp").innerText = state.hp;
        
        if (state.streak !== undefined) {
            document.getElementById("dash-streak").innerText = state.streak;
        }

        document.getElementById("dash-hp-bar").style.width = `${state.hp}%`;
        
        const xpReq = state.level * 100;
        const xpPct = (state.xp / xpReq) * 100;
        
        document.getElementById("dash-xp-bar").style.width = `${xpPct}%`;
        document.getElementById("dash-xp-text").innerText = `${state.xp}/${xpReq} XP`;

    } catch (error) {
        console.error("Failed to load game state:", error);
    }

    try {
        const tasks = await api.getTasks();
        const list = document.getElementById("today-tasks-list");
        
        const pending = tasks.filter(t => !t.completed).slice(0, 3); 

        if (pending.length === 0) {
            list.innerHTML = "<p style='color:var(--text-muted)'>All caught up! Great job.</p>";
        } else {
            list.innerHTML = pending.map(t => `
                <div class="task-item priority-${t.priority?.toLowerCase() || 'medium'}">
                    <span>${t.title}</span>
                    <button class="btn-action" title="Complete" onclick="finishTask(${t.id})">✅</button>
                </div>
            `).join("");
        }
    } catch (error) {
        console.error("Failed to load tasks:", error);
    }
});

async function finishTask(id) {
    await api.completeTask(id);
    location.reload(); 
}

async function quickAddTask() {
    const input = document.getElementById("quick-task-title");
    const title = input.value.trim();

    if(title) {
        await api.addTask({ 
            title: title, 
            priority: "Medium",
            deadline: null 
        });
        
        location.reload();
    }
}