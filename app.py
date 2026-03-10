from flask import Flask, request, render_template
import mysql.connector

app = Flask(__name__)

# صفحة الفورم
@app.route('/')
def index():
    return render_template('index.html')  # ملف HTML موجود في نفس المجلد

# استقبال بيانات الفورم
@app.route('/submit', methods=['POST'])
def submit_form():
    name = request.form['user_name']
    email = request.form['user_email']
    help_text = request.form['user_help']

    # الاتصال بقاعدة البيانات
    db = mysql.connector.connect(
        host="localhost",
        user="root",        # اسم المستخدم الخاص بك
        password="1234",        # كلمة المرور إذا كانت موجودة
        database="my_portfolio"
    )
    cursor = db.cursor()
    cursor.execute(
        "INSERT INTO user (user_name, user_email, user_help) VALUES (%s, %s, %s)",
        (name, email, help_text)
    )
    db.commit()
    db.close()

    return "✅ شكراً، تم استلام البيانات!"

if __name__ == "__main__":
    app.run(debug=True)