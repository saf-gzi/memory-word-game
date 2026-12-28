import random
import time
import os
from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__) # creates web app
app.secret_key = os.environ.get("SECRET_KEY", "dev-secret-change-before-deploy") # used to sign session cookie so players can't tamper with game state

# variables
categories = {
    "animals": ["dog", "cat", "rabbit", "fox", "lion", "elephant", "bat", "eagle",
                "penguin", "ostrich", "cobra", "chameleon", "squid", "octopus",
                "crab", "hummingbird", "tiger", "zebra", "giraffe", "kangaroo",
                "panda", "koala", "wolf", "bear", "deer", "monkey", "turtle",
                "shark", "whale", "owl"],
    "fruits": ["apple", "banana", "orange", "peach", "grape", "apricot", "avocado",
               "plum", "kiwi", "tangerine", "lemon", "lime", "grapefruit",
               "strawberry", "blueberry", "raspberry", "cranberry", "cherry",
               "mango", "pineapple", "papaya", "dragonfruit", "passionfruit",
               "guava", "jackfruit", "starfruit", "lychee", "watermelon",
               "cantaloupe", "honeydew", "fig", "pear", "coconut"],
    "colors": ["red", "blue", "green", "purple", "orange", "pink", "teal",
                "maroon", "grey", "black", "white", "yellow", "brown", "beige",
                "cream", "ivory", "magenta", "burgundy", "emerald", "olive",
                "aqua", "cyan", "navy", "violet", "lavender", "gold", "silver",
                "coral", "turquoise", "indigo"]
}

WIN_LENGTH = 30
TIME_LIMIT = 10

def memorize_seconds(sequence):
    return max(3, 0.5 * len(sequence) + 1)

@app.route("/") # when someone visits homepage, run below function
# serves main HTML file
def home():
    return render_template("index.html")

@app.route("/start", methods=["POST"])
def start():
    category = request.form["category"]
    mode = request.form["mode"]
    deck = categories[category][:]
    random.shuffle(deck)

    session["category"] = category
    session["deck"] = deck
    session["mode"] = request.form["mode"]

    if mode == "freestyle":
        session["sequence"] = []
        return redirect(url_for("add_word_page"))

    sequence = [deck.pop()]
    session["sequence"] = sequence

    session.pop("result", None)
    return redirect(url_for("memorize"))

@app.route("/memorize")
def memorize():
    if "sequence" not in session:
        return redirect(url_for("home"))
    sequence = session["sequence"]
    return render_template("memorize.html", sequence=sequence,
                           seconds=memorize_seconds(sequence))

@app.route("/add-word")
def add_word_page():
    # Shows the word-entry page
    if "sequence" not in session:
        return redirect(url_for("home"))
    return render_template("add_word.html", round=len(session["sequence"]) + 1,
                           category=session["category"],
                           error=session.pop("error", None))

@app.route("/add_word", methods=["POST"])
def add_word():
    sequence = session["sequence"]
    category = session["category"]
    word = request.form["word"].strip().lower()

    if word not in categories[category]:
        session["error"] = "That word is not in this category. Try again."
        return redirect(url_for("add_word_page"))
    if word in sequence:
        session["error"] = "Already in the list. Choose another."
        return redirect(url_for("add_word_page"))

    sequence.append(word)
    session["sequence"] = sequence
    return redirect(url_for("memorize"))

@app.route("/begin-recall", methods=["POST"])
def begin_recall():
    session["recall_start"] = time.time()
    session["total_paused"] = 0
    return redirect(url_for("recall"))

@app.route("/recall")
def recall():
    if "sequence" not in session:
        return redirect(url_for("home"))
    return render_template("recall.html", round=len(session["sequence"]),
                           mode=session["mode"], time_limit=TIME_LIMIT)

@app.route("/pause", methods=["POST"])
def pause():
    session["pause_start"] = time.time()
    return "", 204

@app.route("/resume", methods=["POST"])
def resume():
    if "pause_start" in session:
        paused_for = time.time() - session.pop("pause_start")
        session["total_paused"] = session.get("total_paused", 0) + paused_for
    return "", 204

@app.route("/check", methods=["POST"])
def check():
    sequence = session["sequence"]
    deck = session["deck"]

    # Hard mode: judge time first
    if session["mode"] == "hard":
        elapsed = time.time() - session["recall_start"] - session.get("total_paused", 0)
        if elapsed > TIME_LIMIT:
            session["result"] = {"won": False, "too_slow": True,
                                 "survived": len(sequence) - 1}
            return redirect(url_for("gameover"))

    # Read the answer, differently per mode
    if session["mode"] == "hard":
        words = request.form["guess"].lower().split()
    else:
        words = []
        for i in range(len(sequence)):
            words.append(request.form["word" + str(i)].strip().lower())

    if words == sequence:
        if len(sequence) == WIN_LENGTH:
            session["result"] = {"won": True, "too_slow": False,
                                 "survived": len(sequence)}
            return redirect(url_for("gameover"))

        if session["mode"] == "freestyle":
            return redirect(url_for("add_word_page"))

        if not deck:
            deck = categories[session["category"]][:]
            random.shuffle(deck)
        sequence.append(deck.pop())
        session["sequence"] = sequence
        session["deck"] = deck
        return redirect(url_for("memorize"))
    else:
        session["result"] = {"won": False, "too_slow": False,
                             "survived": len(sequence) - 1}
        return redirect(url_for("gameover"))

@app.route("/gameover")
def gameover():
    if "result" not in session:
        return redirect(url_for("home"))
    result = session["result"]
    return render_template("gameover.html", won=result["won"],
                           too_slow=result["too_slow"],
                           sequence=session["sequence"],
                           survived=result["survived"])

# auto-reloads when changes are saved
if __name__ == "__main__":
    app.run(debug=True)