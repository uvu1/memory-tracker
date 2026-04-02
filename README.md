# usage
`memory_template.db`を`memory.db`にrenameして`items`テーブルに問題と解答をINSERTしてください。
もしくは、事前に英検準2級相当の英単語を20個ほどINSERTした`memory_english_words.db`を`memory.db`にrenameしてください。
その後main.pyを実行すると`items`テーブルからランダムで問題を出題します。

# テーブル構造
## items
出題される問題を設定します。
### id
設問の一意なID(AutoIncrement)
### question
設問の内容
### answer
想定される解答
## attempts
学習者の解答を記録します
### id
解答の一意なID(AutoIncrement)
### item_id
この解答を記録した際に出題された`items.id`
### asked_at
問題を出題した時間(Unix時間)
### input_started_at
解答を入力し始めた時間(Unix時間)
### answered_at
解答を確定した時間(Unix時間)
### response_time_ms
解答の入力を完了するのにかかった時間(answered_at - input_started_atと同値)
### backspace_count
解答の入力中に文字を削除した回数
### user_answer
学習者が入力した解答
### user_confidence
学習者が入力した自信度
### user_judge_correct
学習者が選択した正誤です(0=不正解, 1=正解)
### auto_correct
`items.answer`と`attempts.user_answer`が一致したか(0=不正解, 1=正解)
### correct_answer_snapshot
解答時の`items.answer`です(将来的に`items.answer`が変更される可能性があるため)
### elapsed_since_last_attempt_sec
最後の解答からの経過時間です