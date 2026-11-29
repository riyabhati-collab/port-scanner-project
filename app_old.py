rom flask import Flask, render_template, request

app = Flask(_name_)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        ip = request.form.get("ip", "").strip()

        if ip:
            result = f"Entered IP: {ip}"
        else:
            result = "Please enter an IP address"

    return render_template("index.html", result=result)

if _name_ == "_main_":
    app.run(debug=True)
