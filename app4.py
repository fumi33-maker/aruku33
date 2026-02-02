import streamlit as st
import pandas as pd
from datetime import date

st.title("🐾 散歩ログ・アプリ")

# 1. カレンダーで日付を選択
selected_date = st.date_input("散歩した日を選んでください", date.today())

# 2. 歩数の入力
steps = st.number_input("歩いた数（歩）", min_value=0, step=100)

# 3. 保存ボタン
if st.button("記録を保存する"):
    # 本来はデータベース等に保存しますが、まずは画面に表示
    st.success(f"【記録完了】 {selected_date} は {steps} 歩歩きました！")
    
    # (応用) 簡易的な履歴表示
    st.write("---")
    st.subheader("最近の記録（イメージ）")
    data = {"日付": [selected_date], "歩数": [steps]}
    st.table(pd.DataFrame(data))

    