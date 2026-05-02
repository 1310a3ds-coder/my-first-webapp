import streamlit as st
import pandas as pd

# 1. タイトルを表示
st.title("📊 マイ・業務効率化アプリ")

# 2. メッセージを表示
st.write("これはPythonで作ったWebアプリです。")

# 3. 入力欄を作る
name = st.text_input("あなたのお名前を教えてください")

# 4. ボタンを作る
if st.button("挨拶する"):
    st.success(f"こんにちは、{name}さん！Webアプリの世界へようこそ！")

# 5. おまけ：以前のExcel読み込み機能も付けてみる
st.divider() # 区切り線
st.subheader("Excelプレビュー機能")
# ※以前作った test_data.xlsx のパスをここに貼り付けると、アプリ上で表示されます
# file_path = r"あなたのExcelのパス"
# df = pd.read_excel(file_path)
# st.dataframe(df)




