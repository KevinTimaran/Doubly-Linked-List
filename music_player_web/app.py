"""Main Flask server (Controller)."""

from flask import Flask, flash, redirect, render_template, request, url_for

from core import Playlist

app = Flask(__name__)
app.config["SECRET_KEY"] = "dev-secret-key"

playlist = Playlist()


@app.route("/", methods=("GET",))
def index():
    return render_template(
        "index.html",
        songs=playlist.iter_songs(),
        current_song=playlist.current,
        playlist_is_empty=playlist.is_empty(),
    )


@app.route("/songs", methods=("POST",))
def add_song():
    title = request.form.get("title", "").strip()
    artist = request.form.get("artist", "").strip()

    if not title or not artist:
        flash("Debes completar titulo y artista.", "error")
        return redirect(url_for("index"))

    playlist.add_to_end(title=title, artist=artist)
    flash("Cancion agregada correctamente.", "success")
    return redirect(url_for("index"))


@app.route("/songs/remove", methods=("POST",))
def remove_song():
    title = request.form.get("title", "").strip()

    if not title:
        flash("Ingresa el titulo de la cancion a eliminar.", "error")
        return redirect(url_for("index"))

    was_removed = playlist.remove_by_title(title=title)
    if was_removed:
        flash("Cancion eliminada correctamente.", "success")
    else:
        flash("No se encontro una cancion con ese titulo.", "error")

    return redirect(url_for("index"))


@app.route("/songs/next", methods=("POST",))
def next_song():
    if playlist.is_empty():
        flash("La playlist esta vacia.", "error")
    else:
        playlist.move_forward()
        flash("Navegaste a la siguiente cancion.", "success")

    return redirect(url_for("index"))


@app.route("/songs/previous", methods=("POST",))
def previous_song():
    if playlist.is_empty():
        flash("La playlist esta vacia.", "error")
    else:
        playlist.move_backward()
        flash("Navegaste a la cancion anterior.", "success")

    return redirect(url_for("index"))


@app.route("/songs/reorder", methods=("POST",))
def reorder_songs():
    source_id = request.form.get("source_id", "").strip()
    target_id = request.form.get("target_id", "").strip()

    if not source_id or not target_id:
        flash("No se pudo reordenar la playlist.", "error")
        return redirect(url_for("index"))

    was_reordered = playlist.move_song_before(source_id=source_id, target_id=target_id)
    if was_reordered:
        flash("Orden de reproduccion actualizado.", "success")
    else:
        flash("No fue posible mover esa tarjeta.", "error")

    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
