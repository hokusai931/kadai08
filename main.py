from flask import Flask, request, render_template
import random # ランダムデータ作成のためのライブラリ
from datetime import datetime

app = Flask(__name__)

# 1. プロジェクトのトップ（じゃんけんアプリや、課題のアプリへのリンクを配置するだけ）
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんアプリの入力フォーム
@app.route('/janken/')
def janken():
    # じゃんけんの入力画面のテンプレートを呼び出し
    return render_template('janken_form.html')


# 3. じゃんけんデータ送信先とじゃんけん結果表示画面
@app.route('/janken/play/', methods=["POST"])
def janken_play():

    # <input type="text" id="your_name" name="name">
    name = request.form.get("name")
    if not name:
        name = "名無しさん"
    
    # <input type="radio" id="hand_rock" value="rock" name="hand">
    # <input type="radio" id="hand_scissor" value="scissor" name="hand">
    # <input type="radio" id="hand_paper" value="paper" name="hand">
    hand = request.form.get("hand", None)
    settai_mode = bool(request.form.get("is_settai"))

    if settai_mode:
        if hand == "rock":
            cpu = "scissor"    
        elif hand == "scissor":
            cpu = "paper"    
        elif hand == "paper":
            cpu = "rock"    
        else:
            hand = "rock"
            cpu = "scissor"
    else:
        # リストの中からランダムに選ぶ
        cpu = random.choice(["rock", "scissor", "paper"])

    is_win = False

    # じゃんけん処理
    if hand == cpu:
        result_message = "あいこ"
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    # 渡したいデータを先に定義しておいてもいいし、テンプレートを先に作っておいても良い
    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu,
                           is_win=is_win)

@app.route('/uranai/')
def uranai():
    return render_template('uranai_form.html')

@app.route('/uranai/play/', methods=["POST"])
def uranai_play():
    name = request.form.get("name", "").strip()
    birthday = request.form.get("birthday")

    try:
        # 名前が未入力の場合はエラー
        if not name:
            raise ValueError()

        # 生年月日が未入力の場合はエラー
        if not birthday:
            raise ValueError()

        today_int = int(datetime.now().strftime("%Y%m%d"))

        # 生年月日の形式をチェック
        birth_date = datetime.strptime(birthday, "%Y-%m-%d")
        birth_int = int(birth_date.strftime("%Y%m%d"))

        results_table = [5, 1, 3, 2, 4]
        diff = abs(today_int - birth_int)
        index = (diff * len(name)) % 5
        uranai_rank = results_table[index]

    except ValueError:
        uranai_rank = -1

    if(uranai_rank == 5):
        message = "今日は人生最高の日になるでしょう"
    elif(uranai_rank == 4):
        message = "なにかいいことが起こるかも"
    elif(uranai_rank == 3):
        message = "悪いことが起きないでしょう"
    elif(uranai_rank == 2):
        message = "まわりをよく見ましょう"
    elif(uranai_rank == 1):
        message = "引き篭もれ"
    else:
        message = "入力不備のため失敗しました"

    return render_template('uranai_play.html',
                           result_message=message)

if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8888, debug=True)