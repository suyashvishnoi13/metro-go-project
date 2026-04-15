from flask import Flask, render_template, request

# 👉 Import everything from metro_data.py
from metro_data import GRAPH, STATION_LINES, LINE_COLORS, dijkstra

app = Flask(__name__)

# -------- Load Graph & Stations --------
graph = GRAPH
stations = sorted(graph.keys())


# -------- Routes --------
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        src = request.form.get("source")
        dest = request.form.get("destination")

        # Same source & destination
        if src == dest:
            return render_template(
                "result.html",
                path=[src],
                distance=0,
                stations=stations,
                station_line=STATION_LINES,
                line_colors=LINE_COLORS,
                error="Source and destination are the same"
            )

        # ---- DIJKSTRA CALL ----
        path, distance = dijkstra(graph, src, dest)

        return render_template(
            "result.html",
            path=path,
            distance=distance,
            stations=stations,
            station_line=STATION_LINES,
            line_colors=LINE_COLORS,
            error=None
        )

    return render_template(
        "index.html",
        stations=stations
    )


if __name__ == "__main__":
    app.run(debug=True)
