#flask jinja  nombre apellido ciudad telefono

from flask import Flask, render_template, request

app= Flask (__name__)

@app.route("/")
def index():
    return render_template("index.html",titulo="desarrollo web con flask y jinja2") 
if __name__=="__main__":
    app.run(debug=True)