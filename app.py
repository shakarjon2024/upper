from flask import Flask, render_template, request

app = Flask(__name__)



@app.route('/', methods=["GET", "POST"])
def upper():
    result = ""

    if request.method == "POST":
        name = request.form.get("name")
        result = name.upper()
    
    return render_template("upper.html", result=result)



if __name__ == '__main__':
    app.run(debug=True)
