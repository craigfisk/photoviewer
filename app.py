from flask import Flask, render_template, g
import psycopg2

app = Flask(__name__)

# Replace with your PostgreSQL connection details
DB_NAME = "photoviewer"
DB_USER = "photoviewer_user"
DB_PASS = "Birdfudisprettygood42@#"
DB_HOST = "localhost"

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = psycopg2.connect(
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASS,
            host=DB_HOST
        )
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

@app.route('/')
def show_photos():
    db = get_db()
    cursor = db.cursor()
    # Assuming your table and column names are the same
    cursor.execute("SELECT photo_id, caption, filename FROM photos ORDER BY dt DESC")
    # maybe "order by seq DESC" instead?
    photos = cursor.fetchall()
    cursor.close()
    return render_template('index.html', photos=photos)

if __name__ == '__main__':
    app.run(debug=True)
