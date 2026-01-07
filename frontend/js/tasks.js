document.addEventListener("DOMContentLoaded", loadTasks);

async function loadTasks() {
    const tasks = await api.getTasks();
    const list = document.getElementById("full-task-list");
    list.innerHTML = "";
    tasks.sort((a, b) => a.completed - b.completed);

    tasks.forEach(task => {
        const priorityClass = task.priority ? `priority-${task.priority.toLowerCase()}` : "priority-medium";
        
        const deadlineText = task.deadline 
            ? new Date(task.deadline).toLocaleDateString() 
            : "No Deadline";

        const div = document.createElement("div");
        div.className = `task-item ${priorityClass}`;
        
        if (task.completed) {
            div.style.opacity = "0.5";
        }

        div.innerHTML = `
            <div class="task-info" style="flex: 1;">
                <div style="font-weight: bold; font-size: 1.1em; ${task.completed ? 'text-decoration: line-through;' : ''}">
                    ${task.title}
                </div>
                <div class="task-meta">
                    <span style="color: var(--text-muted);">${task.priority || 'Medium'}</span> • 
                    <span>📅 ${deadlineText}</span>
                    ${task.completed ? '• <span style="color:var(--accent-green)">Completed</span>' : ''}
                </div>
            </div>
            
            <div class="task-actions" style="display: flex; align-items: center;">
                ${task.completed
                    ? ''
                    : `<button class="btn-action" title="Complete" onclick="markComplete(${task.id})">✅</button>`
                }
                
                <button class="btn-delete" title="Delete" onclick="removeTask(${task.id})">🗑️</button>
            </div>
        `;
        
        list.appendChild(div);
    });
}

async function createFullTask() {
    const titleInput = document.getElementById("task-title");
    const priorityInput = document.getElementById("task-priority");
    const deadlineInput = document.getElementById("task-deadline");

    const title = titleInput.value.trim();
    const priority = priorityInput.value;
    const deadline = deadlineInput.value;

    if (!title) {
        alert("Please enter a task title!");
        return;
    }

    const payload = {
        title: title,
        priority: priority,
        deadline: deadline || null
    };

    await api.addTask(payload);

    titleInput.value = "";
    deadlineInput.value = "";
    loadTasks();
}

async function markComplete(id) {
    await api.completeTask(id);
    loadTasks();
}

async function removeTask(id) {
    if (confirm("Are you sure you want to delete this task?")) {
        await api.deleteTask(id);
        loadTasks(); 
    }
}