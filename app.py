# app.py
import streamlit as st
import asyncio
from agents import call_openrouter

st.set_page_config(page_title="新・将軍システム v4.2", page_icon="🏯")

st.title("🏯 新・将軍システム")
st.caption("v4.2 - OpenRouter Free Edition")

with st.sidebar:
    api_key = st.text_input("OpenRouter API Keyを入力せよ", type="password")
    st.write("---")
    st.write("【布陣】")
    st.write("家老: Gemini 2.0 Flash (Free)")
    st.write("参ノ介: Claude 3.5 Haiku (Free)")

if "messages" not in st.session_state:
    st.session_state.messages = []

# 履歴表示
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("主君、御命を！"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    if not api_key:
        st.warning("APIキーを入力してくだされ！")
    else:
        with st.chat_message("assistant"):
            with st.status("⚔️ 家臣たちが軍議中...", expanded=True) as status:
                # 5人同時にリクエスト
                names = ["壱ノ助", "弐ノ介", "参ノ介", "肆ノ介", "伍ノ介"]
                tasks = [call_openrouter(name, prompt, api_key) for name in names]
                
                # 並列実行の魔法
                results = asyncio.run(asyncio.gather(*tasks))
                status.update(label="✅ 軍議終了！報告いたします。", state="complete")

            # 最終報告の整形
            report = f"### 🏮 家老・源内より最終報告\n\n"
            for name, res in zip(names, results):
                report += f"**【{name}の報告】**\n{res}\n\n---\n"
            
            st.markdown(report)
            st.session_state.messages.append({"role": "assistant", "content": report})