document.addEventListener("DOMContentLoaded", async () => {
    const state = await api.getGameState();
    console.log("Game State Loaded:", state);

    const levelEl = document.getElementById("game-level");
    if (levelEl) {
        levelEl.innerText = state.level;
    }

    const xpRequired = state.level * 100;
    const xpPercent = (state.xp / xpRequired) * 100;

    const xpBar = document.getElementById("game-xp-bar");
    if (xpBar) {
        xpBar.style.width = `${xpPercent}%`;
    }

    const xpTextElement = document.querySelector(".card p[style*='text-align: right']");
    if (xpTextElement) {
        xpTextElement.innerText = `${state.xp} / ${xpRequired} XP`;
    }

    unlockBadges(state);
});

function unlockBadges(state) {
    const badges = document.querySelectorAll(".badge");
    
    if (state.xp > 0 || state.level > 1) {
        activateBadge(badges[0]);
    }

    if (state.level >= 5) {
        activateBadge(badges[1]);
    }

    if (state.streak >= 7) {
        activateBadge(badges[2]);
    }

    if(state.level >= 10) {
        activateBadge(badges[3]);
    }
}

function activateBadge(element) {
    if (element) {
        element.classList.add("unlocked");
        element.style.opacity = "1";
        element.style.boxShadow = "0 0 10px var(--accent-green)";
        element.style.borderColor = "var(--accent-green)";
    }
}