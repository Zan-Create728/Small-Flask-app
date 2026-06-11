from flask import Flask,render_template,request
app = Flask(__name__)
# This route renders the form
@app.route("/home")
def index():
  return render_template("form.html")

# This routes displays the user name in html
@app.route("/login",methods=["GET","POST"])
def Log():
  info = request.form
  if request.method == "POST":
    msg= "You have succesfully login"
    name = request.form["name"]
    return render_template(
      "signup.html",
      msg=msg,
      name=name
    )
  
if __name__== "__main__":
  app.run(debug=True)