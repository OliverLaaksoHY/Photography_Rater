# PYLINT RAPORT
Pylint gives the following rapport from the app:
```
************* Module app
app.py:1:0: C0114: Missing module docstring (missing-module-docstring)
app.py:6:0: E0401: Unable to import 'flask' (import-error)
app.py:7:0: E0401: Unable to import 'flask' (import-error)
app.py:17:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:24:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:24:16: W0613: Unused argument 'e' (unused-argument)
app.py:29:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:29:14: W0613: Unused argument 'e' (unused-argument)
app.py:34:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:34:19: W0613: Unused argument 'e' (unused-argument)
app.py:39:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:39:26: W0613: Unused argument 'e' (unused-argument)
app.py:42:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:48:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:57:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:61:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:66:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:81:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:89:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:102:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:112:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:128:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:139:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:150:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:158:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:179:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:211:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:211:0: R1710: Either all return statements in a function should return an expression, or none of them should. (inconsistent-return-statements)
app.py:224:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:255:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:261:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:293:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:337:0: C0116: Missing function or method docstring (missing-function-docstring)
app.py:337:0: R1710: Either all return statements in a function should return an expression, or none of them should. (inconsistent-return-statements)
app.py:354:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module db
db.py:1:0: C0114: Missing module docstring (missing-module-docstring)
db.py:2:0: E0401: Unable to import 'flask' (import-error)
db.py:4:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:10:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:10:0: W0102: Dangerous default value [] as argument (dangerous-default-value)
db.py:17:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:20:0: C0116: Missing function or method docstring (missing-function-docstring)
db.py:20:0: W0102: Dangerous default value [] as argument (dangerous-default-value)
************* Module images
images.py:1:0: C0114: Missing module docstring (missing-module-docstring)
images.py:2:0: C0116: Missing function or method docstring (missing-function-docstring)
images.py:2:0: R0913: Too many arguments (7/5) (too-many-arguments)
images.py:2:0: R0917: Too many positional arguments (7/5) (too-many-positional-arguments)
images.py:16:0: C0116: Missing function or method docstring (missing-function-docstring)
images.py:16:0: R0913: Too many arguments (7/5) (too-many-arguments)
images.py:16:0: R0917: Too many positional arguments (7/5) (too-many-positional-arguments)
images.py:31:0: C0116: Missing function or method docstring (missing-function-docstring)
images.py:40:0: C0116: Missing function or method docstring (missing-function-docstring)
images.py:52:0: C0116: Missing function or method docstring (missing-function-docstring)
images.py:60:0: C0116: Missing function or method docstring (missing-function-docstring)
images.py:75:0: C0116: Missing function or method docstring (missing-function-docstring)
images.py:79:0: C0116: Missing function or method docstring (missing-function-docstring)
images.py:92:0: C0116: Missing function or method docstring (missing-function-docstring)
images.py:96:0: C0116: Missing function or method docstring (missing-function-docstring)
images.py:106:0: C0116: Missing function or method docstring (missing-function-docstring)
images.py:111:0: C0116: Missing function or method docstring (missing-function-docstring)
images.py:115:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module seed
seed.py:1:0: C0114: Missing module docstring (missing-module-docstring)
seed.py:10:0: C0103: Constant name "user_count" doesn't conform to UPPER_CASE naming style (invalid-name)
seed.py:11:0: C0103: Constant name "image_count" doesn't conform to UPPER_CASE naming style (invalid-name)
seed.py:12:0: C0103: Constant name "review_count" doesn't conform to UPPER_CASE naming style (invalid-name)
************* Module users
users.py:1:0: C0114: Missing module docstring (missing-module-docstring)
users.py:1:0: E0401: Unable to import 'werkzeug.security' (import-error)
users.py:3:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:11:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:23:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:43:0: C0116: Missing function or method docstring (missing-function-docstring)
users.py:48:0: C0116: Missing function or method docstring (missing-function-docstring)
```
## Let's go through the raport and justify, why certain pylint-notices have not been fixed in the application:

### Docstring-notices, similar to:

app.py:17:0: C0116: Missing function or method docstring (missing-function-docstring)

A conscious decision regarding the development of this application was made against the use of docstring-comments. The same reasoning applies to the missing module docstrings (missing-module-docstring).

### Import-notices
The pylint raport gives similar noices regarding the import commands:

app.py:6:0: E0401: Unable to import 'flask' (import-error)
app.py:7:0: E0401: Unable to import 'flask' (import-error)

These notices do not matter, becauase the import-commands work in the application itself.

### Unused argument
The raport gives similar notices regarding unused arguments in the error handlers:

app.py:24:16: W0613: Unused argument 'e' (unused-argument)

Flask requires the error handler functions to accept the error object as an argument even though the application does not use it. The argument can therefore not be removed without breaking the error handling.

### Missing return statement
The raport has the similar notices to the following notice regarding missing return statement:
app.py:211:0: R1710: Either all return statements in a function should return an expression, or none of them should. (inconsistent-return-statements)

These notices regard a situation, where a function is handling methods "GET" and "POST" but not other methods. For example the notice above is regarding this function.
```python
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
```
The decorator of the function demands that the method has to be either "GET" or "POST". Thus there is no risk of the funciton not returning a value.

### Constant name

The raport has the similar notices like the following notiec regarding constant name: 

seed.py:10:0: C0103: Constant name "user_count" doesn't conform to UPPER_CASE naming style (invalid-name)

The developer of application is of the opinion that in the situations of these constant name notices, the lower cased versions suit the readability / aesthetics of the code better.

### Too many arguments
The raport has the similar notices to the following notice regarding the number of arguments:

images.py:2:0: R0913: Too many arguments (7/5) (too-many-arguments)
images.py:2:0: R0917: Too many positional arguments (7/5) (too-many-positional-arguments)

In the opinion of the developer these cases of having multiple arguments are an intentional way to keep the code clean and readable. Introducing dataclasses or nesting functions to alleviate function parameter load would not have any merit to its investment in the opinion of the developer.

### Dangerous default value
The raport has the following notices regarding default value:

db.py:10:0: W0102: Dangerous default value [] as argument (dangerous-default-value)
db.py:20:0: W0102: Dangerous default value [] as argument (dangerous-default-value)

For example the first notice is regarding to the following function: 
``
def execute(sql, params=[]):
    con = get_connection()
    result = con.execute(sql, params)
    con.commit()
    g.last_insert_id = result.lastrowid
    con.close()
``
Here the parameters default value [] is an empty list. Here the problem could be, that the same default value list object is divided between all calls of the function and if one particular called list were to have its contents altered, this change would affect other calls as well. In practice in this case it doesn't matter, however, because the code does not alter these list objects.
