# ===== setup =====
# Setup check: is everything from the course installed?
import numpy, pandas, matplotlib, seaborn, sklearn
for lib in (numpy, pandas, matplotlib, seaborn, sklearn):
    print(f"{lib.__name__:12} {lib.__version__}")
print("All five libraries import fine.")

# ===== plan =====
# Study plan calculator
plan = [
    (1, "Python refresher"), (2, "NumPy + Pandas start"), (3, "Pandas + visuals"),
    (4, "Statistics"), (5, "Supervised learning I"), (6, "Supervised II + unsupervised"),
    (7, "Evaluation + features"), (8, "Scikit-learn workflows"), (9, "Project 1"),
    (10, "Project 2"), (11, "Project 3 + Kaggle"), (12, "Deploy, interview, career"),
]
low, high = 6, 8                                # hours per week from the plan
print("Weeks:", len(plan))
print(f"Total hours: {len(plan) * low} to {len(plan) * high}")
my_hours = 4
total = len(plan) * 7                           # the middle of 6-8
print(f"At {my_hours} hours a week, the same work takes about {total / my_hours:.0f} weeks "
      f"({total / my_hours / 4.345:.1f} months)")

# ===== daily =====
# Small every day vs a lot once a week (same 3.5 hours)
daily_minutes, days = 30, 7
weekly_total = daily_minutes * days / 60
print(f"30 min x 7 days = {weekly_total} hours, in 7 sessions")
print(f"3.5 hours once = {weekly_total} hours, in 1 session")
print("Days per week your brain sees the topic: 7 vs 1")
print(f"Over 12 weeks: {7 * 12} touches vs {1 * 12}")

# ===== log =====
# The confusion log from the plan: a few sentences after each part
log = []
def note(part, text):
    log.append(f"Part {part}: {text}")
note(1, "I mix up list and tuple. Mutable vs immutable?")
note(3, "merge vs join, which one when?")
note(5, "p-value is not the chance the idea is true.")
print("\n".join(log))
print(f"\n{len(log)} notes. This list becomes your interview prep (Part 16).")
