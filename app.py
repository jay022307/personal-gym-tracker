import streamlit as st
import pandas as pd
import os

st.set_page_config(page_title="Personal Gym Tracker", layout="centered")

st.title("🏋️ Personal Gym Tracker")

FILE = "workout.csv"

# ✅ Create CSV if not exists
if not os.path.exists(FILE):
    df = pd.DataFrame(columns=["Exercise", "Reps", "Sets"])
    df.to_csv(FILE, index=False)

# ✅ Load data
df = pd.read_csv(FILE)

# Sidebar menu
choice = st.sidebar.selectbox(
    "Menu",
    ["Home", "Add Workout", "Delete Workout", "Workout Suggestion", "Daily Workout", "Supplements", "Gym Shop"]
)

# ---------------- HOME ----------------
if choice == "Home":
    st.subheader("🏠 Dashboard")

    st.info("💡 Motivation is temporary, discipline is permanent.")

    total = len(df)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Workouts", total)

    with col2:
        st.metric("Weekly Goal", "5")

    with col3:
        progress = min(total / 5, 1.0)
        st.metric("Progress", f"{int(progress*100)}%")

    st.write("### 📊 Weekly Progress")
    st.progress(progress)

    if total == 0:
        st.warning("Start your journey today 🚀")
    elif total < 5:
        st.info("Keep going 💪")
    else:
        st.success("Goal achieved 🔥")

    if st.button("➕ Quick Add Pushups"):
        new_data = {"Exercise": "Pushups", "Reps": 10, "Sets": 3}
        df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)
        df.to_csv(FILE, index=False)
        st.success("Added!")

# ---------------- ADD WORKOUT ----------------
elif choice == "Add Workout":
    st.subheader("Add Workout")

    exercise = st.text_input("Exercise Name")
    reps = st.number_input("Reps", min_value=0)
    sets = st.number_input("Sets", min_value=0)

    if st.button("Add"):
        if exercise:
            new_data = {"Exercise": exercise, "Reps": reps, "Sets": sets}
            df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)
            df.to_csv(FILE, index=False)
            st.success("Workout added!")
        else:
            st.warning("Enter exercise name")

# ---------------- DELETE WORKOUT ----------------
elif choice == "Delete Workout":
    st.subheader("❌ Delete Workout")

    if not df.empty:
        workout_list = [
            f"{i+1}. {row['Exercise']} ({row['Sets']}x{row['Reps']})"
            for i, row in df.iterrows()
        ]

        selected = st.selectbox("Select Workout", workout_list)

        if st.button("Delete"):
            index = workout_list.index(selected)
            df = df.drop(index)
            df.to_csv(FILE, index=False)
            st.success("Workout deleted!")
    else:
        st.warning("No workouts to delete")

# ---------------- WORKOUT SUGGESTION ----------------
elif choice == "Workout Suggestion":
    st.subheader("Workout Suggestions 🏃")

    level = st.selectbox("Level", ["Beginner", "Intermediate", "Advanced"])

    if level == "Beginner":
        st.write("Pushups → 3x10")
        st.write("Squats → 3x12")

    elif level == "Intermediate":
        st.write("Bench Press → 4x8")
        st.write("Deadlift → 4x6")

    else:
        st.write("Heavy Bench → 5x5")
        st.write("Deadlift → 5x5")

# ---------------- DAILY WORKOUT ----------------
elif choice == "Daily Workout":
    st.subheader("Daily Workout")

    day = st.selectbox(
        "Select Day",
        ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    )

    plans = {
        "Monday": "Chest + Triceps",
        "Tuesday": "Back + Biceps",
        "Wednesday": "Legs",
        "Thursday": "Shoulders",
        "Friday": "Full Body",
        "Saturday": "Cardio",
        "Sunday": "Rest"
    }

    st.success(plans[day])

# ---------------- SUPPLEMENTS ----------------
elif choice == "Supplements":
    st.subheader("Supplements Guide")

    option = st.selectbox("Type", ["Protein", "Creatine"])

    if option == "Protein":
        st.write("MuscleBlaze, ON Gold Standard, MyProtein")
        st.info("1.2g – 2g protein per kg body weight")
    else:
        st.write("MuscleBlaze Creatine, ON Creatine")
        st.info("3g – 5g per day")

# ---------------- GYM SHOP ----------------
elif choice == "Gym Shop":
    st.subheader("🛒 Gym Shop")

    st.markdown("[🎒 Gym Bag](https://www.amazon.in/s?k=gym+bag)")
    st.markdown("[👟 Shoes](https://www.amazon.in/s?k=gym+shoes)")
    st.markdown("[🧤 Gloves](https://www.amazon.in/s?k=gym+gloves)")
    st.markdown("[🏋️ Belt](https://www.amazon.in/s?k=weightlifting+belt)")
    st.markdown("[🥤 Shaker](https://www.amazon.in/s?k=protein+shaker)")

# ---------------- HISTORY ----------------
st.subheader("📋 Workout History")

if not df.empty:
    for i, row in df.iterrows():
        st.write(f"{i+1}. {row['Exercise']} - {row['Sets']}x{row['Reps']}")
else:
    st.write("No workouts yet")