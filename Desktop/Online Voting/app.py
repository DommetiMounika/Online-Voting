from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = "secret123"

# dynamic candidates
candidates = ["Rashmitha", "Teja sri", "Sarika"]
votes = {name: 0 for name in candidates}
users_voted = []

# 🔐 Login
@app.route('/', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        session['user'] = request.form.get('username')
        return redirect('/vote')
    return render_template('login.html')


# 🗳 Voting Page
@app.route('/vote', methods=['GET','POST'])
def vote():
    global candidates, votes, users_voted

    if 'user' not in session:
        return redirect('/')

    message = ""
    user = session['user']

    if request.method == 'POST':
        form = request.form   # 🔥 important

        # ✅ Vote
        if form.get('vote'):
            if user in users_voted:
                message = "❌ You already voted!"
            else:
                choice = form.get('vote')
                if choice in votes:
                    votes[choice] += 1
                    users_voted.append(user)
                    message = "✅ Vote submitted!"

        # ✅ Add Candidate
        if form.get('new_candidate'):
            name = form.get('new_candidate')
            if name and name not in candidates:
                candidates.append(name)
                votes[name] = 0
                message = "➕ Candidate added!"

        # ✅ Delete Candidate (FINAL FIX)
        if form.get('delete_candidate'):
            name = form.get('delete_candidate')

            print("DELETE CLICKED:", name)  # debug

            if name in candidates:
                candidates.remove(name)
                votes.pop(name, None)
                users_voted.clear()
                message = f"❌ {name} removed!"

    total = sum(votes.values())
    winner = max(votes, key=votes.get) if votes else ""

    return render_template(
        'vote.html',
        votes=votes,
        candidates=candidates,
        message=message,
        total=total,
        winner=winner
    )


# 🔓 Logout
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)