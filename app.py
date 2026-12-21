import streamlit as st
import pandas as pd
from questions import QUESTIONS
from evaluator import evaluate_answer
from history import init_db, save_attempt, load_attempts

st.set_page_config(page_title='InterviewIQ | AI-style Interview Practice', page_icon='🎯', layout='wide')
st.title('🎯 InterviewIQ')
st.caption('Role-specific mock interview practice with explainable NLP feedback | Samvedita Soumya')
st.info('Scores are experimental TF-IDF and concept-matching heuristics, not a judgment of communication skills, hiring eligibility or actual interview performance.')
st.warning('On Streamlit Community Cloud, local SQLite history can reset and may be shared among visitors. Use fictional answers; do not enter personal information.')
init_db()

practice, history_tab = st.tabs(['Practice', 'Performance history'])
with practice:
    role = st.selectbox('Choose your target role', list(QUESTIONS))
    bank = QUESTIONS[role]
    index = st.selectbox('Interview question', range(len(bank)), format_func=lambda i: bank[i]['question'])
    item = bank[index]
    st.markdown('#### ' + item['question'])
    with st.form(f'answer_{item["id"]}'):
        answer = st.text_area('Your answer', height=180, placeholder='Explain in your own words and include a practical example...')
        submitted = st.form_submit_button('Evaluate my answer', type='primary')
    if submitted:
        try:
            result = evaluate_answer(answer, item['reference'], item['concepts'])
        except ValueError as exc:
            st.error(str(exc))
        else:
            save_attempt(role, item, answer.strip(), result)
            a,b,c = st.columns(3)
            a.metric('Heuristic score',f'{result["score"]}/100')
            b.metric('Text similarity',f'{result["similarity_pct"]}%')
            c.metric('Concept coverage',f'{result["concept_coverage_pct"]}%')
            st.progress(result['score']/100)
            st.write('**Feedback:**',result['feedback'])
            st.write('**Covered concepts:**',', '.join(result['found']) or 'None detected')
            st.write('**Missing concepts:**',', '.join(result['missing']) or 'None detected')
            with st.expander('Reference answer (for learning)'):
                st.write(item['reference'])
with history_tab:
    attempts = load_attempts()
    if attempts:
        frame = pd.DataFrame(attempts)
        a,b = st.columns(2)
        a.metric('Recorded attempts',len(frame))
        b.metric('Average heuristic score',f'{frame["score"].mean():.1f}/100')
        graph = frame.sort_values('id').set_index('created_at')[['score']]
        st.line_chart(graph)
        st.dataframe(frame[['created_at','role','question','score','similarity_pct','concept_coverage_pct']], hide_index=True, use_container_width=True)
        st.download_button('Export history CSV',frame.to_csv(index=False).encode('utf-8'),'interviewiq_history.csv','text/csv')
    else:
        st.info('No answers evaluated yet. Complete a practice question to see your progress.')
