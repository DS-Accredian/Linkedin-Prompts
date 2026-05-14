import streamlit as st
import pandas as pd
from data import PROMPTS
from styles import apply_styles
from fpdf import FPDF
import io
import os
import json
import re
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# Page Configuration
st.set_page_config(
    page_title="The LinkedIn Architect",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply custom styles
apply_styles()

class ArchitectPDF(FPDF):
    def header(self):
        # Official LinkedIn Blue Header
        self.set_fill_color(0, 119, 181)
        self.rect(0, 0, 210, 40, 'F')
        self.set_font('Helvetica', 'B', 22)
        self.set_text_color(255, 255, 255)
        self.cell(0, 20, 'THE LINKEDIN ARCHITECT', new_x="LMARGIN", new_y="NEXT", align='C')
        self.set_font('Helvetica', 'I', 10)
        self.cell(0, 5, 'Your Strategic Optimization Roadmap', new_x="LMARGIN", new_y="NEXT", align='C')
        self.ln(20)

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f'Page {self.page_no()}', align='C')

def get_llm_recommendations(responses):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        st.error("⚠️ GROQ_API_KEY is missing. Please add it to your .env file. Falling back to default recommendations.")
        return [1, 2, 4, 5, 8], "Strategic Analysis: Using default recommendations due to missing API key."
    
    try:
        client = Groq(api_key=api_key)
        
        library_index = json.dumps({p['id']: p['title'] for p in PROMPTS})
        
        system_prompt = (
            "You are a LinkedIn Strategist. Analyze the user's granular selections from the LinkedIn Architect diagnostic. "
            "Identify exactly 5 of the most high-impact Prompt IDs from the provided library index that address these specific friction points. "
            "\n\nLogic Instructions:\n"
            "- If user selected 'Board Role Search' and 'Executive', prioritize Prompt #35.\n"
            "- If user selected 'Repurposing Content', prioritize prompts from Section 08.\n"
            "\nReturn ONLY a JSON object with two keys: 'ids' (a list of 5 integers) and 'rationale' (a brief 2-3 sentence strategic summary of why these were chosen)."
            f"\n\nLibrary Index:\n{library_index}"
        )
        
        user_message = f"User Profile Responses:\n{json.dumps(responses, indent=2)}"
        
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_message}
            ],
            model="llama-3.1-8b-instant",
            temperature=0.2,
            response_format={"type": "json_object"}
        )
        
        res = json.loads(chat_completion.choices[0].message.content)
        ids = res.get('ids', [1, 2, 4, 5, 8])
        rationale = res.get('rationale', "These prompts were selected to address your core profile gaps and growth objectives.")
        return ids, rationale
        
    except Exception as e:
        st.error(f"⚠️ Error communicating with LLM: {str(e)}. Falling back to default recommendations.")
        return [1, 2, 4, 5, 8], "Strategic Analysis: Fallback due to communication error."

def generate_professional_pdf(prompts):
    pdf = ArchitectPDF()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()
    
    for p in prompts:
        pdf.set_x(10)
        # Title Card
        pdf.set_fill_color(243, 246, 248)
        pdf.set_font('Helvetica', 'B', 14)
        pdf.set_text_color(0, 119, 181)
        title = f"PROMPT {p['id']}: {p['title']}"
        pdf.cell(190, 12, text=title.encode('latin-1', 'replace').decode('latin-1'), new_x="LMARGIN", new_y="NEXT", fill=True)
        pdf.ln(2)
        
        pdf.set_x(10)
        # Meta
        pdf.set_font('Helvetica', 'B', 9)
        pdf.set_text_color(100, 100, 100)
        meta = f"SECTION: {p['section']} | INPUT: {p['input']}"
        pdf.cell(190, 6, text=meta.encode('latin-1', 'replace').decode('latin-1'), new_x="LMARGIN", new_y="NEXT")
        pdf.ln(4)
        
        pdf.set_x(10)
        # Body
        pdf.set_font('Helvetica', '', 10)
        pdf.set_text_color(29, 34, 38)
        body = p['prompt'].replace('\u2014', '-').replace('\u2013', '-').replace('\u201c', '"').replace('\u201d', '"').replace('\u2019', "'").replace('\u2022', '-')
        pdf.multi_cell(190, 5, text=body.encode('latin-1', 'replace').decode('latin-1'), new_x="LMARGIN", new_y="NEXT")
        pdf.ln(6)
        
        pdf.set_x(10)
        # Tips Card
        pdf.set_fill_color(255, 249, 242)
        pdf.set_font('Helvetica', 'B', 9)
        pdf.set_text_color(195, 125, 22)
        pdf.cell(190, 8, text="PREMIUM EXPERT TIPS", new_x="LMARGIN", new_y="NEXT", fill=True)
        
        pdf.set_font('Helvetica', 'I', 9)
        pdf.set_text_color(133, 91, 27)
        for tip in p['pro_tips']:
            pdf.set_x(10)
            clean_tip = f"- {tip}".replace('\u2014', '-').replace('\u2013', '-').replace('\u201c', '"').replace('\u201d', '"').replace('\u2019', "'").replace('\u2022', '-')
            pdf.multi_cell(190, 5, text=clean_tip.encode('latin-1', 'replace').decode('latin-1'), new_x="LMARGIN", new_y="NEXT")
        
        pdf.ln(15)
        
    return pdf.output()

def main():
    # Sidebar
    with st.sidebar:
        st.title("🏛️ The Architect")
        st.markdown("---")
        st.markdown("### Strategic Guide")
        st.info("""
        1. **Architect Phase**: Complete the diagnostic to map your profile architecture.
        
        2. **Refinement Phase**: Review prioritized prompts for your career stage.
        
        3. **Deployment**: Use AI to generate high-conversion LinkedIn copy.
        """)
        st.markdown("---")
        
        if 'step' not in st.session_state:
            st.session_state.step = 1
        
        prog = min(st.session_state.step / 7.0, 1.0)
        st.write(f"Architecture Progress: {int(prog * 100)}%")
        st.progress(prog)

    # Main Heading
    st.title("🏛️ Build Your LinkedIn Architecture")
    
    if st.session_state.step <= 7:
        with st.container():
            st.write(f"**Step {st.session_state.step} of 7**")
            
            if st.session_state.step == 1:
                st.subheader("Professional Identity")
                identity = st.segmented_control(
                    "I am a...",
                    options=["Corporate Professional", "Entrepreneur", "Career Pivoter", "Executive", "Student", "Freelancer/Solopreneur", "Consultant/Coach"],
                    key="id_q"
                )
                if st.button("Next Step →", disabled=not identity):
                    st.session_state.identity = identity
                    st.session_state.step += 1
                    st.rerun()

            elif st.session_state.step == 2:
                st.subheader("Growth Objectives")
                objectives = st.pills(
                    "My main goals are (Select all that apply):",
                    options=["SEO Visibility", "Lead Generation", "Job Hunting", "Thought Leadership", "Media/Speaking", "Attracting Talent (Hiring)", "Board Role Search"],
                    selection_mode="multi",
                    key="obj_q"
                )
                if st.button("Next Step →", disabled=len(objectives or []) == 0):
                    st.session_state.objectives = objectives
                    st.session_state.step += 1
                    st.rerun()

            elif st.session_state.step == 3:
                st.subheader("Content Architecture Gaps")
                gaps = st.pills(
                    "I feel my profile is weak in:",
                    options=["Headline/Hook", "\"About\" Story", "Experience Metrics", "Visual Branding", "Keyword Density", "Featured Media Section"],
                    selection_mode="multi",
                    key="gap_q"
                )
                if st.button("Next Step →", disabled=len(gaps or []) == 0):
                    st.session_state.gaps = gaps
                    st.session_state.step += 1
                    st.rerun()

            elif st.session_state.step == 4:
                st.subheader("Social Proof Needs")
                hurdles = st.pills(
                    "I need better:",
                    options=["Recommendations", "Skill Endorsements", "Portfolio/Case Studies", "Certifications", "Volunteer/Board Impact"],
                    selection_mode="multi",
                    key="hurd_q"
                )
                if st.button("Next Step →", disabled=len(hurdles or []) == 0):
                    st.session_state.hurdles = hurdles
                    st.session_state.step += 1
                    st.rerun()

            elif st.session_state.step == 5:
                st.subheader("Content Hurdles")
                q5_special = st.pills(
                    "My content struggle is:",
                    options=["Strategy/Planning", "Virality/Engagement", "Long-form Writing", "Social Selling", "Repurposing Content", "Video Storytelling"],
                    selection_mode="multi",
                    key="adv_q"
                )
                if st.button("Next Step →", disabled=len(q5_special or []) == 0):
                    st.session_state.q5_special = q5_special
                    st.session_state.step += 1
                    st.rerun()

            elif st.session_state.step == 6:
                st.subheader("Networking Activity")
                network = st.pills(
                    "I want to improve my:",
                    options=["Cold Outreach", "Alumni Networking", "Industry Groups", "Info Interviews", "Influencer Partnerships", "Nurturing Existing Leads"],
                    selection_mode="multi",
                    key="aud_q"
                )
                if st.button("Next Step →", disabled=len(network or []) == 0):
                    st.session_state.network = network
                    st.session_state.step += 1
                    st.rerun()

            elif st.session_state.step == 7:
                st.subheader("Implementation Capacity")
                capacity = st.segmented_control(
                    "My weekly time commitment:",
                    options=["Maintenance (5m/day)", "Sprint (15m/day)", "Deep Dive (2h/week)", "Weekend Warrior (4h+ block)"],
                    key="cap_q"
                )
                if st.button("Generate My Custom Strategy", disabled=not capacity):
                    st.session_state.capacity = capacity
                    st.session_state.step += 1
                    st.rerun()
                    
            if st.session_state.step > 1:
                if st.button("← Previous Step"):
                    st.session_state.step -= 1
                    st.rerun()

    else:
        st.balloons()
        st.subheader("🎯 Your Strategic Roadmap")
        
        responses = {
            'identity': st.session_state.get('identity'),
            'objectives': st.session_state.get('objectives', []),
            'gaps': st.session_state.get('gaps', []),
            'hurdles': st.session_state.get('hurdles', []),
            'q5_special': st.session_state.get('q5_special', []),
            'network': st.session_state.get('network', []),
            'capacity': st.session_state.get('capacity')
        }
        
        with st.spinner("Analyzing Architecture..."):
            rec_ids, rationale = get_llm_recommendations(responses)
            
        st.success("✅ Strategic Analysis Complete")
        st.progress(1.0)
        
        with st.container(border=True):
            st.markdown("### 💡 Why this was selected")
            st.write(rationale)
            
        rec_prompts = [p for p in PROMPTS if p['id'] in rec_ids]
        
        t1, t2 = st.tabs(["🎯 Priority Strategy", "📚 Full Archive"])
        
        with t1:
            st.write(f"**Custom Strategy for {responses['identity']} profile.**")
            
            for p in rec_prompts:
                with st.expander(f"Prompt {p['id']}: {p['title']}"):
                    st.markdown(f"**Section:** {p['section']} | **Input:** `{p['input']}`")
                    st.code(p['prompt'], language="markdown")
                    
                    for tip in p['pro_tips']:
                        st.info(f"✨ **Pro Tip:** {tip}")
            
            st.markdown("---")
            col1, col2 = st.columns(2)
            
            txt_content = "THE LINKEDIN ARCHITECT STRATEGY\n\n"
            for p in rec_prompts:
                txt_content += f"PROMPT {p['id']}: {p['title']}\n\n{p['prompt']}\n\n---\n\n"
            col1.download_button("💾 Download as TXT", data=txt_content, file_name="strategy.txt")
            
            try:
                pdf_data = generate_professional_pdf(rec_prompts)
                col2.download_button(
                    label="📄 Export Professional PDF",
                    data=bytes(pdf_data),
                    file_name="LinkedIn_Architecture_Strategy.pdf",
                    mime="application/pdf"
                )
            except Exception as e:
                col2.error(f"PDF generation failed: {str(e)}")

        with t2:
            st.subheader("Complete Library Access")
            for section in sorted(list(set(p['section'] for p in PROMPTS))):
                with st.expander(f"📂 {section}"):
                    section_prompts = [p for p in PROMPTS if p['section'] == section]
                    for sp in section_prompts:
                        st.markdown(f"**{sp['id']}. {sp['title']}**")
                        st.code(sp['prompt'][:100] + "...", language="markdown")
                        if st.button(f"View Full {sp['id']}", key=f"v_{sp['id']}"):
                            st.info(sp['prompt'])

        if st.button("Start New Architecture"):
            st.session_state.step = 1
            st.rerun()

if __name__ == "__main__":
    main()
