from flask import Flask, request, render_template_string
from donor import Donor
from database import donor_records

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        name = request.form['name']
        blood_group = request.form['blood_group']
        contact = request.form['contact']
        email = request.form['email']
        age = int(request.form['age'])
        gender = request.form['gender']
        new_donor = Donor(name, blood_group, contact, email, age, gender)
        donor_records.append(new_donor)
        return f"Donor Registered! User ID: {new_donor.user_id} <a href='/'>Register Another</a>"
    return render_template_string('''
        <form method="post">
            Name: <input name="name"><br>
            Blood Group: <input name="blood_group"><br>
            Contact: <input name="contact"><br>
            Email: <input name="email"><br>
            Age: <input name="age"><br>
            Gender: <input name="gender"><br>
            <input type="submit" value="Register">
        </form>
        <a href="/donors">View All Donors</a>
    ''')

@app.route('/donors')
def view_donors():
    html = "<h2>Registered Donors</h2><ul>"
    for donor in donor_records:
        d = donor.get_info()
        html += f"<li>{d['UserID']}: {d['Name']} - {d['Blood Group']}</li>"
    html += "</ul><a href='/'>Back to Register</a>"
    return html

@app.route('/search')
def search():
    user_id = request.args.get('user_id', '')
    for donor in donor_records:
        if donor.user_id == user_id:
            return str(donor.get_info())
    return "Donor not found."

if __name__ == "__main__":
    app.run(debug=True)