from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

model = joblib.load(
    "C:\\Users\\dell\\Desktop\\Basic ML projects\\Student Performance\\model\\train_model.pk1"
)

def generate_feedback(performance_index, study_hrs, sleep_hrs, ext_act, sam_pps, focus_lvl, stress_lvl):
    feedback = []

    if performance_index < 60:
        feedback.append("Your predicted performance is low. Try increasing study hours.")

    if study_hrs < 2:
        feedback.append("You are studying less than recommended. Try increasing study hours.")

    if sleep_hrs < 6:
        feedback.append("You are sleeping less than recommended. Poor sleep affects learning.")

    if ext_act == 0:
        feedback.append("Participating in extracurricular activities can help refresh your mind.")

    if sam_pps < 5:
        feedback.append("Try solving more sample papers to improve understanding.")

    if focus_lvl < 3:
        feedback.append("Work on improving your focus skills.")

    if stress_lvl > 7:
        feedback.append("High stress detected. Try relaxation techniques.")
    elif stress_lvl < 3:
        feedback.append("Your stress level is low. Keep it up!")

    return feedback


@app.route("/", methods=["GET", "POST"])
def home():
    performance_index = None
    feedback = None

    if request.method == "POST":
        study_hrs = float(request.form["hours_studied"])
        sleep_hrs = float(request.form["hours_slept"])
        ext_act = int(request.form["extracurricular"])
        sam_pps = float(request.form["papers_solved"])
        focus_lvl = float(request.form["focus_level"])
        stress_lvl = float(request.form["stress_level"])

        X_new = pd.DataFrame([{
            "Hours Studied": study_hrs,
            "Sleep Hours": sleep_hrs,
            "Extracurricular Activities": ext_act,
            "Sample Question Papers Practiced": sam_pps,
            "Focus Level": focus_lvl,
            "Stress Level": stress_lvl
            }])

        performance_index = model.predict(X_new)[0]

        feedback = generate_feedback(
            performance_index,
            study_hrs,
            sleep_hrs,
            ext_act,
            sam_pps,
            focus_lvl,
            stress_lvl
        )

    return render_template(
        "index.html",
        performance_index=performance_index,
        feedback=feedback
    )


if __name__ == "__main__":
    app.run(debug=True)
