from flask import Flask, render_template, redirect, url_for
from config import Config
from models import db, Post
from forms import PostForm

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

#@app.before_first_request
#def create_tables():
#    db.create_all()

@app.route('/')
def index():
    posts = Post.query.all()
    return render_template('index.html', posts=posts)

@app.route('/create', methods=['GET', 'POST'])
def create_post():
    form = PostForm()
    if form.validate_on_submit():
        new_post = Post(title=form.title.data, content=form.content.data)
        db.session.add(new_post)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('create.html', form=form)

if __name__ == '__main__':
    app.run(debug=True)