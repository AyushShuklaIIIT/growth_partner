const API_BASE = "http://127.0.0.1:5000";

const api = {
    // Generic Fetch Wrapper
    async request(endpoint, method = "GET", body = null) {
        const options = {
            method,
            headers: { "Content-Type": "application/json" },
        };
        if (body) options.body = JSON.stringify(body);

        try {
            const response = await fetch(`${API_BASE}${endpoint}`, options);
            return await response.json();
        } catch (error) {
            console.error(`API Error on ${endpoint}:`, error);
            return null;
        }
    },

    async getTasks() { return await this.request("/tasks"); },
    
    async addTask(data) { return await this.request("/tasks", "POST", data); },
    
    async completeTask(id) { return await this.request(`/tasks/${id}/complete`, "POST"); },
    async deleteTask(id) { return await this.request(`/tasks/${id}`, "DELETE"); },

    async getProgress() { return await this.request("/progress"); },
    async getGameState() { return await this.request("/game/state"); }
};