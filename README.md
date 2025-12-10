# Lab 08 — Build, Train, and Deploy a Recommender System (ML Mini-Lab)

Welcome to **Software Engineering Toolkit** 👋  

In this lab, you will build your first **machine learning pipeline** following the typical industry workflow:

1. **Prepare data** (clean → aggregate → transform)
2. **Train a simple ML model** (Collaborative Filtering)
3. **Evaluate the model**
4. **Persist the model** (save to disk)
5. **Deploy the model inside your backend**
6. **Serve predictions via an API endpoint**

The goal is to introduce you to the **full lifecycle** of ML inside a software product — not deep theory, but the engineering setup that allows ML to exist in real applications.

Your data comes from the existing table:

```

analytics_log(activity_id, learner_id, value, timestamp)

```

You will use it to train a **basic recommender system** that predicts which activities a learner is most likely to find valuable.

---

## Learning outcomes

By the end of this lab, you should be able to:

- Load analytic event logs into a modeling dataset.
- Create a learner–activity matrix.
- Train a simple Collaborative Filtering model.
- Save a trained ML model to disk.
- Load the model inside an API service.
- Expose recommendations via a REST endpoint.
- Understand the practical ML lifecycle:
  **data → model → persist → deploy → serve**.

---

## How the lab works

1. Clone or fork the repo.
2. Follow the tasks in `LAB_STORY.md`.
3. For each task:
   - Create an issue.
   - Implement on a feature branch.
   - Open a PR and request peer review.
4. Demo your recommendation endpoint to the TA.

---

## Repo structure

- `LAB_STORY.md` — narrative + task list.
- `src/ml/` — ML model code (you will create this).
- `src/app/` — backend code where you will add the serving endpoint.
- `.github/` — issue & PR templates.
- `CHECKPOINTS.md` — TA checklist.

Good luck — today you become an ML engineer 🚀
