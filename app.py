from flask import Flask
app = Flask(__name__) # Here we are creating the app instance

#decorators
@app.route('/')
def landing_page():
    return  '<h2>Flask Mastery Series</h2>'

@app.route('/my_name')
def my_name():
    return '<h3>Mary</h3>'

if __name__ == '__main__':
    app.run(debug=True)