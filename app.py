from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

DATA_FILE = "data/network.json"

def load_network():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {"nodes": [], "edges": []}

def save_network(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/topology")
def topology():
    network = load_network()
    return render_template("topology.html", network=json.dumps(network))

@app.route("/api/network", methods=["GET"])
def get_network():
    return jsonify(load_network())

@app.route("/api/add_node", methods=["POST"])
def add_node():
    network = load_network()
    data = request.json
    node = {
        "id": data["id"],
        "label": data["name"],
        "type": data["type"],
        "region": data["region"],
        "cloud": data["cloud"],
        "title": f"{data['type']}\nRegion: {data['region']}\nCloud: {data['cloud']}"
    }
    network["nodes"].append(node)
    save_network(network)
    return jsonify({"success": True, "node": node})

@app.route("/api/add_edge", methods=["POST"])
def add_edge():
    network = load_network()
    data = request.json
    edge = {
        "from": data["from_node"],
        "to": data["to_node"],
        "label": data.get("connection_type", "peering")
    }
    network["edges"].append(edge)
    save_network(network)
    return jsonify({"success": True, "edge": edge})

@app.route("/api/reset", methods=["POST"])
def reset():
    save_network({"nodes": [], "edges": []})
    return jsonify({"success": True})

if __name__ == "__main__":
    app.run(debug=True)
