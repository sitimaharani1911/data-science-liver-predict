


from flask import Flask, render_template, request

app = Flask(__name__)

# Placeholder model
class PlaceholderModel:
    def predict(self, features):
        return [0] * len(features)

model = PlaceholderModel()

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/mahasiswa')
def get_mahasiswa():
    return render_template('mahasiswa.html')

if __name__ == '__main__':
    app.run(debug=True)
