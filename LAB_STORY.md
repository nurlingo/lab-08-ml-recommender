
# Story – Lab 08: Build and Deploy a Recommender System

Your platform now logs learner activity in:

```

analytics_log(activity_id, learner_id, value, timestamp)

```

This log records:
- which activity a learner interacted with,
- how many times,
- how valuable or successful the interaction was,
- when it occurred.

The product team now wants a feature that many real learning platforms use:

> **Personalized recommendations for what a learner should do next.**

Your job is to build a **simple recommender system** and integrate it into your backend.  
This lab demonstrates **the typical setup in real ML teams**:

1. **Data extraction →**
2. **Feature engineering →**
3. **Model training →**
4. **Model persistence →**
5. **Model deployment →**
6. **Model serving via an API endpoint.**

This is an engineering-heavy, not theory-heavy, lab.  
Your goal is to make the model *work end-to-end*, even if it is a very simple one.

---

# Model Type (Recommended)

Use a **Collaborative Filtering (CF)** approach based on learner–activity interactions.

Steps:

1. Build a matrix:

```

rows = learners
columns = activities
values = average(value per learner/activity) OR event count

```

2. Compute similarity between learners:

```

similarity(learner A, learner B) = cosine_sim(vector_A, vector_B)

```

3. For a target learner:
   - find the top K similar learners
   - look at activities they interacted with
   - rank activities the target learner has *not* done yet
   - return top recommendations

This can be implemented with:
- **NumPy** or
- **pandas** or
- **sklearn NearestNeighbors**

**No external ML frameworks are required.**

---

# API Requirements

Create an endpoint:

```

GET /ml/recommendations/{learner_id}

````

Response example:

```json
[
  { "activity_id": 12, "score": 0.82 },
  { "activity_id": 3, "score": 0.74 },
  { "activity_id": 7, "score": 0.69 }
]
````

This endpoint should:

* load the trained model,
* compute recommendations for the given learner,
* return top N results.

---

# Tasks

> 🔁 Every non-trivial task must have its own GitHub issue and PR.

---

## PART 1 — ML Data Preparation

### 1. Extract and clean data

Issue:

* `[ML] Load analytics_log into a modeling dataset`

You must:

* Load rows from DB.
* Pivot/group data into a learner–activity matrix.
* Normalize or fill missing values (e.g., 0).

---

## PART 2 — Model Training

### 2. Train a Collaborative Filtering model

Issue:

* `[ML] Train CF model on learner–activity matrix]`

Actions:

* Build similarity matrix OR nearest-neighbors index.
* Implement function: `recommend_for_learner(learner_id)`.

Keep it simple.
Goal: it works, not perfect accuracy.

### 3. Evaluate model (light)

Issue:

* `[ML] Light evaluation of recommenders]`

Examples of evaluation:

* Check diversity of recommendations.
* Inspect for a few learners manually.

---

## PART 3 — Model Persistence

### 4. Save trained model

Issue:

* `[ML] Persist model to pickle file]`

Save:

* model object (CF matrix or neighbors index)
* mapping of learner_ids to matrix indexes
* mapping of activity_ids to matrix indexes

Store files under:

```
src/ml/artifacts/
```

---

## PART 4 — ML Model Service (Backend Integration)

### 5. Create ML service in backend

Issue:

* `[ML] Add ML service that loads model on startup]`

Create:

```
src/ml/service.py
```

On app startup:

* load the model from artifacts
* expose function `get_recommendations(learner_id)`

---

## PART 5 — Serving Predictions via API

### 6. Create endpoint: GET /ml/recommendations/{learner_id}

Issue:

* `[ML] Serve recommendations from ML model]`

Requirements:

* Validate learner ID exists.
* Compute recommendation scores.
* Return JSON array of recommended activity_ids + score.

---

## PART 6 — Deployment

### 7. Update Docker Compose

Issue:

* `[DevOps] Update Docker to include ML artifacts & startup loading]`

Ensure:

* ML model is bundled with backend container.
* App loads model correctly on server.

TA will test on deployed server.

---

# Stretch Tasks (Optional)

Choose any:

* Add fallback to `popular activities` if learner has no history.
* Add hybrid recommender (CF + popularity).
* Add ability to recompute model via `/ml/train` endpoint.
* Add caching for repeated learners.
* Integrate with Telegram bot (optional).
* Integrate with web dashboard.

---
