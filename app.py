
from flask import Flask, render_template, request, jsonify, redirect
from monitor import get_system_stats
from process_manager import (
    get_top_processes,
    search_process,
    kill_process
)
from database import init_db, insert_stats, get_history

app = Flask(__name__)

init_db()


@app.route("/")
def home():

    stats = get_system_stats()

    insert_stats(
        stats["cpu"],
        stats["ram"],
        stats["disk"],
        stats["sent"],
        stats["recv"]
    )

    search = request.args.get("search", "")

    if search:
        processes = search_process(search)
    else:
        processes = get_top_processes()

    return render_template(
        "index.html",
        stats=stats,
        processes=processes,
        search=search
    )


@app.route("/history")
def history():

    rows = get_history()

    cpu = [r[0] for r in rows]
    ram = [r[1] for r in rows]
    disk = [r[2] for r in rows]

    return jsonify({
        "cpu": cpu,
        "ram": ram,
        "disk": disk
    })


@app.route("/kill/<int:pid>")
def kill(pid):

    kill_process(pid)

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)

