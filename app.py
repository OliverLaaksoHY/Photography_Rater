import sqlite3
import re
import secrets
import math

from flask import Flask
from flask import abort, flash, redirect, render_template, request, session, make_response
import markupsafe

import images
import users

app = Flask(__name__)
app.secret_key = str(secrets.token_hex(16))

@app.template_filter()
def show_lines(content):
    content = str(markupsafe.escape(content))
    content = content.replace("\n", "<br />")
    return markupsafe.Markup(content)


@app.errorhandler(400)
def bad_request(e):
    return render_template("400.html"), 400


@app.errorhandler(403)
def forbidden(e):
    return render_template("403.html"), 403


@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404


@app.errorhandler(500)
def internal_server_error(e):
    return render_template("500.html"), 500

def try_fetch_image(image_id: int):
    image = images.get_image(image_id)
    if not image:
        abort(404)
    return image

def try_fetch_image_with_rights(image_id: int):
    image = images.get_image(image_id)
    if not image:
        abort(404)

    if not session.get("user_id") or image["user_id"] != session["user_id"]:
        abort(403)
    return image

def require_login():
    if not session.get("user_id"):
        abort(403)

def check_csrf():
    token = request.form["csrf_token"]
    if not token or token != session["csrf_token"]:
        abort(403)

def parse_classes(form):
    all_classes = images.get_all_classes()
    classes = []
    selected = {}
    for entry in form.getlist("classes"):
        if entry:
            class_title, class_value = entry.split(":")
            if class_title not in all_classes:
                abort(403)
            if class_value not in all_classes[class_title]:
                abort(403)
            classes.append((class_title, class_value))
            selected[class_title] = class_value
    return all_classes, classes, selected

def image_filled(form):
    return {
        "title": form["title"],
        "description": form["description"],
        "focal_length": form["focal_length"],
        "location": form["location"],
    }

def validate_image_fields(title, description, focal_length, location):
    errors = []
    if not title or len(title) > 50:
        errors.append("Error: Title must be between 1 and 50 letters")
    if not description or len(description) > 500:
        errors.append("Error: Description must be between 1 and 500 letters")
    if not re.search("^[1-9][0-9]{0,2}$", focal_length):
        errors.append("Error: Focal length must be between 1mm and 999 mm")
    if not location:
        errors.append("Error: A location is required")
    return errors

@app.route("/user/<int:user_id>")
def show_user(user_id):
    user = users.get_user(user_id)
    if not user:
        abort(403)
    imgs = users.get_user_posts(user_id)
    ratio = users.get_user_review_ratios(user_id)
    return render_template("show_user.html", user=user, images=imgs, ratio=ratio)

@app.route("/")
@app.route("/<int:page>")
def index(page=1):
    page_size = 10
    thread_count = images.get_image_count()
    page_count = math.ceil(thread_count / page_size)
    page_count = max(page_count, 1)

    if page < 1:
        return redirect("/1")
    if page > page_count:
        return redirect("/" + str(page_count))

    imgs = images.get_images(page, page_size)

    return render_template("index.html", page=page, page_count=page_count, images=imgs)

@app.route("/find_image")
def find_image():
    query = request.args.get("query")
    if query:
        results = images.search_image(query)
    else:
        query = ""
        results = []

    return render_template("find_image.html", query=query, results=results)

@app.route("/imagefile/<int:image_id>")
def show_imagefile(image_id):
    image = try_fetch_image(image_id)
    imagefile = image["imagefile"]
    if not imagefile:
        abort(404)

    response = make_response(bytes(imagefile))
    response.headers.set("Content-Type", "image/jpeg")
    return response

@app.route("/image/<int:image_id>")
def show_image(image_id):
    image = try_fetch_image(image_id)
    classes = images.get_classes(image_id)
    reviews = images.get_reviews(image_id)
    return render_template("show_image.html", image=image, classes=classes,
                           reviews=reviews, filled={})

@app.route("/edit_image/<int:image_id>")
def edit_image(image_id):
    require_login()
    image = try_fetch_image_with_rights(image_id)
    all_classes = images.get_all_classes()
    classes = {}
    for entry in classes:
        classes[entry] = []
    for entry in images.get_classes(image_id):
        classes[entry["title"]] = entry["value"]

    filled = {
        "title": image["title"],
        "description": image["description"],
        "focal_length": image["focal_length"],
        "location": image["geolocation"],
    }

    return render_template("edit_image.html", image=image, classes=classes,
                           all_classes=all_classes, filled=filled)

@app.route("/update_image", methods=["POST"])
def update_image():
    check_csrf()
    require_login()
    image_id = request.form["image_id"]
    image = try_fetch_image_with_rights(image_id)

    title = request.form["title"].strip()
    description = request.form["description"].strip()
    focal_length = request.form["focal_length"]
    location = request.form["location"].strip()
    errors = validate_image_fields(title, description, focal_length, location)

    all_classes, classes, selected = parse_classes(request.form)
    filled = image_filled(request.form)

    if errors:
        for error in errors:
            flash(error)
        return render_template("edit_image.html", image=image, classes=selected,
                               all_classes=all_classes, filled=filled)

    try:
        images.update_image(image_id, title, description, focal_length, location,
                            session["user_id"], classes)
    except sqlite3.IntegrityError:
        flash("Error: Title already exists")
        return render_template("edit_image.html", image=image, classes=selected,
                               all_classes=all_classes, filled=filled)

    return redirect("/image/"+str(image_id))

@app.route("/remove_image/<int:image_id>", methods = ["GET", "POST"])
def remove_image(image_id):
    require_login()
    image = try_fetch_image_with_rights(image_id)
    if request.method == "GET":
        return render_template("remove_image.html", image=image)
    if request.method == "POST":
        check_csrf()
        if "remove" in request.form:
            images.remove_image(image_id)
            return redirect("/")
        return redirect("/image/"+str(image_id))

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return render_template("register.html", filled={})

    username = request.form["username"].strip()
    password1 = request.form["password1"]
    password2 = request.form["password2"]

    errors = []
    if not username or len(username) > 50:
        errors.append("Error: Username must be between 1 and 50 characters")
    if not password1.strip():
        errors.append("Error: A password is required")
    if password1 != password2:
        errors.append("Error: Passwords do not match")
    if errors:
        for error in errors:
            flash(error)
        filled = {"username": request.form["username"]}
        return render_template("register.html", filled=filled)

    try:
        users.create_user(username, password1)
    except sqlite3.IntegrityError:
        flash("Error: Username taken")
        filled = {"username": request.form["username"]}
        return render_template("register.html", filled=filled)
    flash("account successfully created")
    return redirect("/login")

@app.route("/add_image")
def add_image():
    require_login()
    classes = images.get_all_classes()
    return render_template("add_image.html", classes=classes, filled={}, selected={})

@app.route("/create_review", methods=["POST"])
def create_review():
    check_csrf()
    require_login()
    image_id = request.form["image_id"]
    image = try_fetch_image(image_id)

    errors = []
    score = request.form["score"]
    if not re.search("^[0-5]$", score):
        errors.append("Error: Score must be either 0, 1, 2, 3, 4 or 5")
    review_text = request.form["review_text"]
    if len(review_text) > 300:
        errors.append("Error: Review text must be at most 300 characters")
    if images.has_reviewed(image_id, session["user_id"]):
        errors.append("Error: You have already reviewed this image")

    if errors:
        for error in errors:
            flash(error)
        classes = images.get_classes(image_id)
        reviews = images.get_reviews(image_id)
        filled = {
            "score": request.form["score"],
            "review_text": request.form["review_text"],
        }
        return render_template("show_image.html", image=image, classes=classes,
                               reviews=reviews, filled=filled)

    images.add_review(image_id, session["user_id"], score, review_text)
    return redirect("/image/"+str(image_id))

@app.route("/create_image", methods=["POST"])
def create_image():
    check_csrf()
    require_login()

    title = request.form["title"].strip()
    description = request.form["description"].strip()
    focal_length = request.form["focal_length"]
    location = request.form["location"].strip()
    errors = validate_image_fields(title, description, focal_length, location)

    file = request.files["image"]
    if not file or not file.filename:
        errors.append("Error: No image given")
    elif not (file.filename.lower().endswith(".jpg") or file.filename.lower().endswith(".png")):
        errors.append("Error: Wrong file format (jpg or png)")

    image = file.read()
    if len(image) > 10 * 1000 * 1000:
        errors.append("Error: Image file size too large (above 10 MB)")

    all_classes, classes, selected = parse_classes(request.form)
    filled = image_filled(request.form)

    if errors:
        for error in errors:
            flash(error)
        return render_template("add_image.html", classes=all_classes,
                               filled=filled, selected=selected)

    try:
        if images.title_exists(title):
            flash("Error: Title already exists")
            return render_template("add_image.html", classes=all_classes,
                                   filled=filled, selected=selected)
        images.add_image(title, image, description, focal_length, location,
                         session["user_id"], classes)
    except sqlite3.IntegrityError:
        flash("Error: Title already exists")
        return render_template("add_image.html", classes=all_classes,
                               filled=filled, selected=selected)

    return redirect("/")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        user_id = users.check_login(username, password)
        if user_id:
            session["user_id"] = user_id
            session["username"] = username
            session["csrf_token"] = secrets.token_hex(16)
            return redirect("/")

        flash("Wrong username or password")
        return redirect("/login")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")
