from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        # In a real application, you would hash the password and save to a database here.
        print(f"Received registration for: {username} ({email})")
        
        return redirect(url_for('success'))
    
    return render_template('signup.html')

@app.route('/success')
def success():
    return "<h3>Signup Successful! Welcome aboard.</h3>"

if __name__ == '__main__':
    app.run(debug=True)