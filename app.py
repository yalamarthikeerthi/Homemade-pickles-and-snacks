from flask import Flask, render_template

app = Flask(__name__)

products = [
{
"name":"Mango Pickle",
"price":250,
"image":"mango_pickle.jpg"
},
{
"name":"Lemon Pickle",
"price":220,
"image":"lemon_pickle.jpg"
},
{
"name":"Murukku",
"price":150,
"image":"murukku.jpg"
},
{
"name":"Mixture",
"price":120,
"image":"mixture.jpg"
}
]

@app.route("/")
def home():
    return render_template("index.html", products=products)

if __name__ == "__main__":
    app.run(debug=True)