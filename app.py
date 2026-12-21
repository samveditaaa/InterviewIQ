import random
import streamlit as st
import pandas as pd
from questions import QUESTIONS
from evaluator import evaluate_answer

st.set_page_config(page_title="InterviewIQ | Mock Interview", page_icon="🎯", layout="wide")
st.markdown("""
<style>
.block-container {max-width: 1000px; padding-top: 2rem; padding-bottom: 4rem}
.iq-hero {padding: 1.7rem 2rem; border-radius: 20px; background: linear-gradient(115deg,#15264a,#31498c); color: #fff; margin-bottom:1.4rem}
.iq-hero h1 {font-size:2.3rem; margin:0; color:white}
.iq-hero p {margin:.5rem 0 0; color:#e5eaff}
.iq-question {border-left: 5px solid #6885ff; padding:1.1rem 1.5rem; background:rgba(120,135,180,.08);border-radius:0 12px 12px 0; margin:1rem 0}
.small-label {letter-spacing:.12em; text-transform:uppercase; font-size:.8rem;opacity:.75}
</style>
""", unsafe_allow_html=True)
st.markdown('<div class="iq-hero"><div class="small-label">INTERVIEW PREPARATION STUDIO</div><h1>🎯 InterviewIQ</h1><p>Practice realistic multi-question technical rounds. Finish first, review your feedback at the end.</p></div>', unsafe_allow_html=True)
st.caption("Built by Samvedita Soumya · Explainable NLP baseline · Self-paced text interview")
with st.expander("How scoring and privacy work", expanded=False):
    st.write("Each answer is compared with a sample reference using TF-IDF cosine similarity and literal concept matching. Scores are approximate learning signals—not human interview grades. Paraphrases can be underrated.")
    st.write("Your answers are kept in your Streamlit session and can be downloaded at the end. This mock interview does not store answers in the shared SQLite database. Do not enter private data.")

if "mock_session" not in st.session_state:
    st.session_state.mock_session = None

def start_session(role, count):
    st.session_state.mock_session = {
        "role":role,
        "items":random.sample(QUESTIONS[role], count),
        "index":0,
        "responses":[],
        "complete":False,
    }

def reset_session():
    st.session_state.mock_session = None

session = st.session_state.mock_session
if session is None:
    st.subheader("Configure your interview")
    left, right = st.columns([3,2])
    with left:
        role = st.selectbox("Target role", list(QUESTIONS))
    with right:
        count = st.select_slider("Round length", options=[7,8], value=8, format_func=lambda n:f"{n} questions")
    st.markdown("**What to expect:** eight questions or a shorter seven-question round, one question per screen, no feedback until the final review, and a downloadable scorecard.")
    st.info("Questions are randomly selected from an original eight-question bank for your chosen role.")
    if st.button("Start mock interview", type="primary", use_container_width=True):
        start_session(role,count)
        st.rerun()
else:
    total = len(session["items"])
    if not session["complete"]:
        index = session["index"]
        item = session["items"][index]
        top_left,top_right=st.columns([3,1])
        top_left.markdown("#### "+session["role"]+" · Technical interview")
        top_right.caption(f"QUESTION {index+1} / {total}")
        st.progress(index/total, text=f"{index} of {total} answers completed")
        st.markdown('<div class="iq-question"><div class="small-label">INTERVIEWER</div><h3>'+item["question"]+'</h3></div>', unsafe_allow_html=True)
        with st.form(key=f"mock_form_{index}"):
            answer=st.text_area("Your response", height=210, key=f"response_{index}", placeholder="Explain your thinking clearly, just as you would to an interviewer.")
            submitted=st.form_submit_button("Submit & finish round" if index == total-1 else "Submit & next question", type="primary", use_container_width=True)
        if submitted:
            if not answer.strip():
                st.error("Please enter an answer to continue.")
            else:
                outcome=evaluate_answer(answer,item["reference"],item["concepts"])
                session["responses"].append({
                    "question":item["question"],"answer":answer.strip(),"reference":item["reference"],**outcome
                })
                session["index"]+=1
                session["complete"]=session["index"]==total
                st.rerun()
        if st.button("Exit this round"):
            reset_session()
            st.rerun()
    else:
        responses=session["responses"]
        rows=[{
            "Question #":i+1,
            "Question":response["question"],
            "Score / 100":response["score"],
            "Text similarity %":response["similarity_pct"],
            "Concept coverage %":response["concept_coverage_pct"],
        } for i,response in enumerate(responses)]
        frame=pd.DataFrame(rows)
        st.success("Interview complete — your review is ready.")
        st.subheader("Performance scorecard")
        c1,c2,c3=st.columns(3)
        c1.metric("Questions answered", f"{len(responses)}/{total}")
        c2.metric("Average heuristic score", f'{frame["Score / 100"].mean():.0f}/100')
        c3.metric("Average concept coverage",f'{frame["Concept coverage %"].mean():.0f}%')
        st.bar_chart(frame.set_index("Question #")["Score / 100"])
        st.markdown("### Question-by-question coaching")
        for i,response in enumerate(responses,1):
            with st.expander(f'Q{i} · {response["score"]}/100 — {response["question"]}'):
                st.markdown("**Your answer**")
                st.write(response["answer"])
                st.markdown("**Evaluator feedback**")
                st.write(response["feedback"])
                st.markdown("**Concepts matched**")
                st.write(", ".join(response["found"]) or "No literal matches")
                st.markdown("**Concepts to review**")
                st.write(", ".join(response["missing"]) or "No missing terms detected")
                st.markdown("**Example answer**")
                st.write(response["reference"])
        st.download_button("Download scorecard (CSV)",frame.to_csv(index=False).encode("utf-8"),"interviewiq_scorecard.csv",mime="text/csv")
        if st.button("Start another interview",type="primary",use_container_width=True):
            reset_session()
            st.rerun()
