from flask import Flask, jsonify

from controllers.book_controller import book_router

app = Flask(__name__)
app.register_blueprint(blueprint=book_router)


@app.route('/')
def hello_world():
    return jsonify({"status": "ok"})


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5050, debug=True)
