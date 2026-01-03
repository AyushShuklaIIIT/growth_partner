# Growth Partner – Rules & Logic

This document defines the growth, productivity, and gamification rules
used in the Growth Partner application.

---

## 🎯 Core Objective
Help users stay consistent in daily self-improvement by combining:
- Task management
- Visual progress
- Game-like motivation (XP, Level, HP)

---

## ✅ Task Rules

- A task represents one meaningful action (study, workout, habit).
- Tasks can be marked as **completed** or **pending**.
- Each task gives **10 XP** on completion.
- A task can only be completed once.

---

## 📊 Progress Rules

- Progress is calculated as:
  
  completed_tasks / total_tasks × 100

- Progress is shown as:
  - Daily percentage
  - Weekly trend (future scope)

---

## 🎮 XP (Experience Points)

- XP is earned only by completing tasks.
- Default XP per task: **10**
- XP resets after leveling up.

---

## 🆙 Level System

- Level starts at **1**
- Level up condition:
  
  level × 100 XP

- On level up:
  - Level increases by 1
  - XP resets to 0
  - HP is restored to 100

---

## ❤️ HP (Health Points)

- HP represents motivation and consistency.
- HP starts at **100**
- HP decreases when:
  - User skips all tasks for a day (future rule)
- HP increases when:
  - User completes tasks regularly

---

## 🔁 Streak System (Planned)

- A streak is counted when at least one task is completed daily.
- Missing a day breaks the streak.
- Long streaks give bonus XP (future scope).

---

## ⏳ Data Retention

- Tasks older than **30 days** are automatically deleted.
- Progress data is kept lightweight to ensure fast performance.

---

## 🚀 Future Enhancements

- Daily challenges
- Badge & reward system
- User profiles & authentication
- AI-based task suggestions

---

## 🧠 Design Philosophy

- Simple rules → sustainable habits
- Progress over perfection
- Consistency beats intensity
