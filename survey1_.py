import streamlit as st
import pandas as pd
from groq import Groq

#--------------------------------------------------------------------------------------------------

st.set_page_config(
    page_title="How Does Your Digital Life Affect You?",
    page_icon="🌿",
    layout="wide"
)

# ----------------------------- LOOK & FEEL ONLY -----------------------------
st.markdown("""
<style>

/* ---------- App background ---------- */
.stApp {
    background:
        radial-gradient(circle at 10% 10%, rgba(124, 58, 237, 0.08), transparent 28%),
        radial-gradient(circle at 90% 15%, rgba(14, 165, 233, 0.08), transparent 30%),
        linear-gradient(180deg, #f8fafc 0%, #f1f5f9 100%);
}

/* ---------- Main page width ---------- */
.block-container {
    max-width: 1180px;
    padding-top: 1.5rem;
    padding-bottom: 4rem;
}

/* ---------- Main hero ---------- */
.hero-card {
    background: linear-gradient(135deg, #312e81 0%, #6d28d9 52%, #0284c7 100%);
    padding: 28px 30px;
    border-radius: 22px;
    color: white;
    margin-bottom: 24px;
    box-shadow: 0 14px 34px rgba(49, 46, 129, 0.20);
}

.hero-card h1 {
    margin: 0;
    font-size: 2.15rem;
    font-weight: 800;
    letter-spacing: -0.02em;
}

.hero-card p {
    margin: 8px 0 0 0;
    font-size: 1.02rem;
    opacity: 0.92;
}

/* ---------- Containers ---------- */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255,255,255,0.92);
    border: 1px solid #e2e8f0 !important;
    border-radius: 18px !important;
    box-shadow: 0 6px 18px rgba(15, 23, 42, 0.06);
    padding: 6px;
    margin-bottom: 18px;
}

/* ---------- Alert boxes used as section headers ---------- */
div[data-testid="stAlert"] {
    border-radius: 14px;
    border: none;
}

/* ---------- Inputs ---------- */
div[data-baseweb="select"] > div,
div[data-testid="stNumberInput"] input,
div[data-testid="stTextInput"] input {
    border-radius: 12px !important;
}

div[data-baseweb="select"] > div {
    background: #ffffff;
    border-color: #dbe4f0;
}

/* ---------- Labels ---------- */
label[data-testid="stWidgetLabel"] p {
    font-weight: 600;
    color: #334155;
}

/* ---------- Pills ---------- */
div[data-testid="stPills"] button {
    border-radius: 999px !important;
}

/* ---------- Sidebar ---------- */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111827 0%, #1e293b 100%);
}

section[data-testid="stSidebar"] * {
    color: #f8fafc;
}

section[data-testid="stSidebar"] div[data-testid="stCheckbox"] {
    padding: 8px 0;
}

/* ---------- Main button ---------- */
div.stButton > button {
    width: 100%;
    border: none;
    border-radius: 14px;
    padding: 0.85rem 1.2rem;
    font-weight: 700;
    font-size: 1.02rem;
    color: white;
    background: linear-gradient(90deg, #7c3aed, #2563eb);
    box-shadow: 0 8px 18px rgba(99, 102, 241, 0.24);
    transition: all .18s ease-in-out;
}

div.stButton > button:hover {
    transform: translateY(-1px);
    box-shadow: 0 10px 22px rgba(99, 102, 241, 0.30);
}

/* ---------- Metrics ---------- */
div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    padding: 14px 16px;
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.05);
}

div[data-testid="stMetricLabel"] {
    font-weight: 700;
}

div[data-testid="stMetricValue"] {
    color: #4338ca;
}

/* ---------- Headings ---------- */
h2, h3 {
    color: #1e293b;
    letter-spacing: -0.01em;
}

/* ---------- Dataframe ---------- */
div[data-testid="stDataFrame"] {
    border-radius: 14px;
    overflow: hidden;
}

/* ---------- Small screens ---------- */
@media (max-width: 768px) {
    .hero-card {
        padding: 22px 20px;
    }

    .hero-card h1 {
        font-size: 1.65rem;
    }

    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero-card">
    <h1>🌿 How Does Your Digital Life Affect You?</h1>
    <p>Explore how your everyday digital habits connect with focus, sleep, emotions and daily balance.</p>
</div>
""", unsafe_allow_html=True)

#-------------------GROQ
def get_groq_recommendation(
    avg_1,
    avg_2,
    avg_3,
    avg_4,
    avg_5,
    overall_avg
):

    prompt = f"""
You are a friendly digital well-being guide.

The user has completed a Digital Psychological Well-being Scale.

Scores range from 1 to 5.
Higher scores indicate greater difficulty or concern.

The scores are:

Digital Self-Regulation: {avg_1:.2f} / 5
Cognitive Functioning: {avg_2:.2f} / 5
Sleep Recovery: {avg_3:.2f} / 5
Emotional Well-being: {avg_4:.2f} / 5
Daily and Social Functioning: {avg_5:.2f} / 5

Overall Score: {overall_avg:.2f} / 5

Based on these scores:

1. Give a short overall interpretation.
2. Identify the areas that need the most attention.
3. Mention the areas where the person is doing relatively well.
4. Give 5 practical digital well-being recommendations.
5. Give a simple 7-day digital well-being challenge.

Important:
- Use simple English.
- Be friendly and encouraging.
- Do not diagnose any psychological or medical condition.
- Do not use frightening language.
- Recommendations should be practical for everyday life.
- Use headings and bullet points.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",

        messages=[
            {
                "role": "system",
                "content":
                "You are a supportive digital well-being assistant. "
                "Provide practical, non-medical guidance."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.5,
        max_tokens=900
    )

    return response.choices[0].message.content




#-----------------------------------------------
data=pd.read_csv("jsurvey.csv")

st.sidebar.markdown("## 🌿 DPWS\n### Survey Menu")
if st.sidebar.checkbox("Data"):
    st.write(data)

#--------------------------------------------------------------------------------------------------

options = ["Never","Rarely","Sometimes","Often","Almost Always"]


normal_score={
    "Never": 1,
    "Rarely": 2,
    "Sometimes": 3,
    "Often": 4,
    "Almost Always": 5
}

reverse_score={
    "Never": 5,
    "Rarely": 4,
    "Sometimes": 3,
    "Often": 2,
    "Almost Always": 1
}



#--------------------------------------------------------------------------------------------------

def calculate_domain_score(score_list): 
#score_list - parameter ..teh data that is passed to the function on which we have to perform operaions
   
    if None in score_list:
        st.warning("Please answer all five questions.")
    
    else:
        s1=normal_score[score_list[0]] # answer 1  [0]-index
        s2=normal_score[score_list[1]] # answer 2  [1]-index ..position -1   
        s3=normal_score[score_list[2]] # answer 3

        if score_list[3]=="NA1": #becoz domain 3 have only 4 options
            s4=0
        else:
            s4=normal_score[score_list[3]] # answer 4

        if score_list[4]=="NA": #becoz domain 3 have only 4 options
            s5=0
        else:
            s5=normal_score[score_list[4]] 

# Q5 is a positive question, so we reverse its score
        s6 = reverse_score[score_list[5]] #answer 5..whenever we write index or position of somethinng always []
    
        total_score=s1+s2+s3+s4+s5+s6
    
        if score_list[3]=="NA1" and score_list[4]=="NA":
            average_score=total_score/4
          
        elif score_list[4]=="NA":
            average_score=total_score/5
          
        else:
            average_score=total_score/6

    return total_score,average_score
        


#--------------------------------------------------------------------------------------------------


if st.sidebar.checkbox("New Survey Response"):
    with st.container(border=True):
        st.info("Demographic Information")
        nam=st.text_input("Name")

        col1,col2,col3=st.columns(3)
        with col1:
            age=st.number_input("Age",max_value=120,min_value=0)

        with col2:
            gen=st.selectbox("Gender",["Male","Female"])

        with col3:
            occ=st.selectbox("Occupation",["Student","Employee","Self-Employed","Homemaker","Unemployed","Retired","Other"])
### --------------------------------------------
###   online life
### ---------------------------------------------

    with st.container(border=True):
        st.warning("🌐 My Online Life : Let's learn about your everyday digital habits ")
        col4,col5=st.columns(2)
        with col4:
            screen_time=st.selectbox("⏰ About how much time do you spend on screens each day for fun?",["Less than 1 hour","1-2 hours","4-6 hours","More than 6 hours"])

        with col5:
            digital_most=st.selectbox("📱 Which digital device do you use the most?",["Smartphone","Tablets","Laptop / Desktop","Television","Other:"])

        use_for = st.pills(
            "🎯 What do you mainly use your digital devices for?", ["📚 Studying", "📲 Social Media /", "🎮 Gaming", "🎥 Watching Videos","💬 Communication (Messaging / Chating)"],
            selection_mode="multi")

#--------------------------------------------------------------------------------------------------

### --------------------------------------------
###   PART 1
### ---------------------------------------------
    with st.container(border=True):
        st.warning(" 📱 Who's in Control: Are you in charge of your screen time, or is your screen in charge of you?")
        col6,col7=st.columns(2)

        with col6:
            p1_q1=st.selectbox("⏰ I end up spending more time on my phone than I expected.",options)

        with col7:
            p1_q2=st.selectbox("🤳❓ I check my phone or other digital devices without a specific reason.",options)

        col8,col9=st.columns(2)
        with col8:
            p1_q3=st.selectbox("🛑 I find it difficult to stop using my phone or digital device.",options)

        with col9:
            p1_q4=st.selectbox("🔄 I interrupt important activities to check my phone or digital device.",options)

        p1_q5=st.selectbox("✅ I can easily control how much time I spend on my phone or other digital devices.",options)
        
        total_1,avg_1=calculate_domain_score([p1_q1,p1_q2,p1_q3,p1_q4,"NA",p1_q5])
        


    ### --------------------------------------------
    ###   PART 2
    ### ---------------------------------------------
    with st.container(border=True):
        st.warning("⚡ Brain Power: How well is your brain working?")
        col10,col11=st.columns(2)

        with col10:
            p2_q1=st.selectbox("🎯 I find it difficult to concentrate after long periods of screen use.",options)
        with col11:
            p2_q2=st.selectbox("📵 My phone or digital device distracts me from important tasks.",options)

        col12,col13=st.columns(2)
        with col12:
            p2_q3=st.selectbox("🤔 After checking my phone or digital device, I sometimes forget what I was doing",options)

        with col13:
            p2_q4=st.selectbox("😵‍💫 I feel mentally tired after using my phone or digital device for a long time.",options)

        p2_q5=st.selectbox("✅ I can stay focused on a task without checking my phone or digital device.",options)

        total_2,avg_2=calculate_domain_score([p2_q1,p2_q2,p2_q3,p2_q4,"NA",p2_q5])




    ###-------------------------------------------
    ### PART3
    ###-------------------------------------------

    with st.container(border=True):
        st.warning("💤 Sweet Dreams: How well do you sleep and recover each night?")
        col15,col16=st.columns(2)

        with col15:
            p3_q1=st.selectbox("🛌 I use phone or digital devices before I sleep.",options)
        with col16:
            p3_q2=st.selectbox("⏰ I lose track of time on my phone and go to bed late.",options)

        col17,col18=st.columns(2)
        with col17:
            p3_q3=st.selectbox("😴 Using my phone or digital device late at night makes me wake up feeling tired.",options)

        with col18:
            p3_q5=st.selectbox("🌞 I usually wake up feeling active and refreshed.",options)

        total_3,avg_3=calculate_domain_score([p3_q1,p3_q2,p3_q3,"NA1","NA",p2_q5])
        




    #---------------------------------------------------------------------------------------------------


    ###-------------------------------------------
    ### PART4
    ###-------------------------------------------
    with st.container(border=True):
        st.warning(" ❤️  How Are You Feeling: How are your digital habits affecting your feelings?")
        col19,col20=st.columns(2)

        with col19:
            p4_q1=st.selectbox("😟 Using my phone or digital device makes me feel stressed.",options)

        with col20:
            p4_q2=st.selectbox("😠 I feel upset when I cannot use my phone or digital device.",options)

        col21,col22=st.columns(2)

        with col21:
            p4_q3=st.selectbox("📱💭 Seeing others on social media sometimes makes me feel less happy about myself.",options)

        with col22:
            p4_q4=st.selectbox("🤗📱 I use my phone or digital device to forget my worries or problems.",options)

        col23,col24=st.columns(2)

        with col23:
            p4_q5=st.selectbox("😩 Spending too much time online makes me feel tired and drained.",options)

        with col24:
            p4_q6=st.selectbox("💛   Using my phone or digital device usually makes me feel happy.",options)


        total_4,avg_4=calculate_domain_score([p4_q1,p4_q2,p4_q3,p4_q4,p4_q5,p4_q6]) #call 





    #--------------------------------------------------------------------------------------------------

    ### --------------------------------------------
    ###   PART 5
    ### ---------------------------------------------
    with st.container(border=True):
        st.warning("🌟 Life in Balance ⭐: How well do your digital habits fit into your daily life?")
        col25,col26=st.columns(2)

        with col25:
            p5_q1=st.selectbox("📚 Using my phone or digital device gets in the way of my daily responsibilities.",options)

        with col26:
            p5_q2=st.selectbox("👨‍👩‍👧‍👦 I spend less quality time with my family or friends because of my phone or digital device.",options)

        col27,col28=st.columns(2)
        with col27:
            p5_q3=st.selectbox("⏰ I put off important work because I am using my phone or digital device.",options)

        with col28:
            p5_q4=st.selectbox("⚖️ I find it hard to balance my online and offline life",options)

        p5_q5=st.selectbox("✅ I manage my daily responsibilities well even while using my phone or digital device.",options)
        total_5,avg_5=calculate_domain_score([p5_q1, p5_q2, p5_q3, p5_q4,"NA", p5_q5])


#---------------------------------------------------------------------------------------------------------
    st.markdown("### 🌟 Ready to see your result?")


    if st.button("Submit Survey And Veiw My Snapshot"):
        st.balloons()
        st.success("✅ Survey completed successfully!")
        

        st.header("🌟 Your Digital Well-being Snapshot")
        st.write("These scores show patterns across different areas of your digital life.")

        overall_avg = (avg_1+avg_2+avg_3+avg_4+avg_5)/5
        col29,col30,col31=st.columns(3)
        with col29:
            st.metric("📱 Self-Regulation",f"{avg_1:.2f}", border=True)
            st.metric("💗 Mood Matters / Emotional Wellbeing",f"{avg_4:.2f}", border=True)
        with col30:
            st.metric(" Brain Power",f"{avg_2:.2f}", border=True)
            st.metric("👨‍👩‍👧 Life in Balance",f"{avg_5:.2f}", border=True)    
        with col31:
            st.metric("😴 Sleep Recharge",f"{avg_3:.2f}", border=True)
            st.metric("🌟 Overall",f"{overall_avg:.2f}", border=True)
        st.info("If Your score is less, you are on a right track. But if your score is high you are mostly dependent on Digital Devices")



        client = Groq(api_key=st.secrets["GROQ_API_KEY"])
        st.subheader("🤖 AI Digital Well-being Recommendations")

        with st.spinner("Preparing your personalised recommendations..."):

            try:
                recommendation = get_groq_recommendation(
                    avg_1,
                    avg_2,
                    avg_3,
                    avg_4,
                    avg_5,
                    overall_avg
                )

                st.markdown(recommendation)

            except Exception as e:
                st.error("Unable to generate recommendations at the moment.")
                st.write(e)
