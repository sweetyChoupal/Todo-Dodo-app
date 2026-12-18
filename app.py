from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os

app = Flask(__name__)

basedir = os.path.abspath(os.path.dirname(__file__))

app.config['SQLALCHEMY_DATABASE_URI'] = ('sqlite:///' + os.path.join(basedir, 'todo-dodo.db'))
# app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///todo-dodo.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class todo_dodo(db.Model):
    sno = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(50), nullable = False)
    desc = db.Column(db.String(100), nullable = False)
    date = db.Column(db.DateTime, default = datetime.utcnow)

    def __repr__(self):
          return f"{self.sno} - {self.name}"


@app.route('/', methods=["GET", "POST"])
def hello_world():
      if request.method=="POST":
            name = request.form["name"]
            desc = request.form["desc"]
            todo = todo_dodo(name=name, desc=desc)
            db.session.add(todo)
            db.session.commit()

      alltodo = todo_dodo.query.all()
      return render_template('index.html', alltodo=alltodo)

@app.route('/show')
def Products():
     alltodo = todo_dodo.query.all()
     print(alltodo)
     return 'This is a product page'


@app.route('/update/<int:sno>', methods=["GET", "POST"])
def update(sno):
    if request.method == 'POST':
        name = request.form["name"]
        desc = request.form["desc"]
        todo = todo_dodo.query.filter_by(sno=sno).first()
        todo.name = name
        todo.desc = desc
        db.session.add(todo)
        db.session.commit()
        return redirect("/")

    todo = todo_dodo.query.filter_by(sno=sno).first()
    return render_template('update.html', todo=todo)

@app.route('/delete/<int:sno>')
def delete(sno):
    todo = todo_dodo.query.filter_by(sno=sno).first()
    db.session.delete(todo)
    db.session.commit()
    return redirect("/")

if __name__ == "__main__":
        app.run(debug = True)
