from typing import Union

from dotenv import dotenv_values
from flask import Flask, Response, jsonify, request

from controllers import operation

app = Flask(__name__)


@app.route("/")
def server_info() -> str:
    return "My server"


@app.route("/author")
def author() -> Response:
    return jsonify({"name": "scredv", "course": None, "age": None})


@app.route("/sum")
def sum_numbers() -> Union[Response, tuple[Response, int]]:
    a = request.args.get("a", type=int)
    b = request.args.get("b", type=int)
    result = operation(a, b)
    if result is None:
        return jsonify({"error": "a and b must be integers"}), 400
    return jsonify({"sum": result})


def get_port() -> int:
    config = dotenv_values(".env")
    port = config.get("PORT")
    if port:
        return int(port)
    return 5000


if __name__ == "__main__":
    app.run(debug=True, port=get_port())
