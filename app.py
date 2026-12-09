
from flask import Flask, render_template, request
from datetime import date

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    age = None
    error = ""

    today = date.today()
    today_string = today.isoformat()

    if request.method == "POST":

        dob = request.form.get("dob", "")

        try:
            birth_date = date.fromisoformat(dob)

            if birth_date > today:
                error = "Future date is not allowed!"

            else:
                years = today.year - birth_date.year
                months = today.month - birth_date.month
                days = today.day - birth_date.day

                if days < 0:
                    months -= 1

                    if today.month == 1:
                        previous_month = 12
                        previous_year = today.year - 1
                    else:
                        previous_month = today.month - 1
                        previous_year = today.year

                    days += (
                        date(today.year, today.month, 1)
                        - date(previous_year, previous_month, 1)
                    ).days

                if months < 0:
                    years -= 1
                    months += 12

                age = {
                    "years": years,
                    "months": months,
                    "days": days
                }

        except ValueError:
            error = "Please enter a valid birth date!"

    return render_template(
        "index.html",
        age=age,
        error=error,
        today=today_string
    )


if __name__ == "__main__":
    app.run(debug=True)
