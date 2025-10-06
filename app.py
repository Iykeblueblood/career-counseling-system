import streamlit as st
import pandas as pd
import random

class CareerCounselingExpertSystem:
    def __init__(self):
        self.career_corpus = self._initialize_career_corpus()
        self.fallback_careers = self._get_fallback_careers()
        
    def _initialize_career_corpus(self) -> dict:
        """Initialize comprehensive career knowledge corpus"""
        return {
            "Technology": {
                "description": "Careers in software development, IT, and technology innovation",
                "careers": ["Software Developer", "Data Scientist", "Cybersecurity Analyst", "AI Engineer", "Web Developer", "IT Manager"],
                "skills": ["Programming", "Problem-solving", "Logical thinking", "Technical knowledge"],
                "education": "Computer Science degree or coding bootcamp",
                "growth": "Very high demand with excellent salaries",
                "keywords": ["technical", "programming", "computers", "technology", "coding", "software"]
            },
            "Healthcare": {
                "description": "Medical and healthcare professions focused on helping people",
                "careers": ["Doctor", "Nurse", "Pharmacist", "Physical Therapist", "Medical Researcher", "Healthcare Administrator"],
                "skills": ["Empathy", "Scientific knowledge", "Attention to detail", "Communication"],
                "education": "Varies from Bachelor's to Professional degrees",
                "growth": "Always in demand with good job security",
                "keywords": ["helping", "medical", "health", "biology", "science", "care"]
            },
            "Business": {
                "description": "Management, entrepreneurship, and business operations",
                "careers": ["Business Manager", "Entrepreneur", "Marketing Manager", "Financial Analyst", "HR Specialist", "Project Manager"],
                "skills": ["Leadership", "Communication", "Strategic thinking", "Financial literacy"],
                "education": "Business Administration, MBA preferred",
                "growth": "Good opportunities with experience",
                "keywords": ["business", "management", "leadership", "money", "entrepreneur", "marketing"]
            },
            "Creative Arts": {
                "description": "Creative fields involving design, arts, and innovation",
                "careers": ["Graphic Designer", "Writer", "Musician", "Architect", "Video Editor", "Game Designer"],
                "skills": ["Creativity", "Visual thinking", "Communication", "Technical skills"],
                "education": "Arts degree or portfolio-based",
                "growth": "Competitive but rewarding for talented individuals",
                "keywords": ["creative", "arts", "design", "writing", "music", "drawing"]
            },
            "Engineering": {
                "description": "Technical careers solving practical problems through engineering",
                "careers": ["Mechanical Engineer", "Civil Engineer", "Electrical Engineer", "Chemical Engineer", "Aerospace Engineer"],
                "skills": ["Mathematics", "Physics", "Problem-solving", "Technical design"],
                "education": "Engineering degree required",
                "growth": "Stable with good compensation",
                "keywords": ["engineering", "technical", "math", "physics", "build", "design"]
            },
            "Education": {
                "description": "Teaching and educational professions",
                "careers": ["Teacher", "Professor", "Education Consultant", "School Counselor", "Trainer"],
                "skills": ["Communication", "Patience", "Knowledge transmission", "Leadership"],
                "education": "Education degree + certification",
                "growth": "Stable with good benefits",
                "keywords": ["teaching", "education", "learning", "helping", "kids", "students"]
            },
            "Science & Research": {
                "description": "Scientific research and development careers",
                "careers": ["Research Scientist", "Lab Technician", "Environmental Scientist", "Biotechnologist", "Physicist"],
                "skills": ["Analytical thinking", "Research methods", "Scientific knowledge", "Curiosity"],
                "education": "Bachelor's minimum, often Master's/PhD",
                "growth": "Good in specialized fields",
                "keywords": ["science", "research", "lab", "experiment", "discovery", "analysis"]
            }
        }
    
    def _get_fallback_careers(self):
        """Get random careers for fallback recommendations"""
        all_careers = []
        for field in self.career_corpus.values():
            all_careers.extend(field["careers"])
        return all_careers
    
    def generate_recommendations(self, user_choices: dict) -> dict:
        """Always return recommendations - guaranteed!"""
        
        # Score each career field based on user choices
        field_scores = {}
        
        for field_name, field_data in self.career_corpus.items():
            score = 0
            
            # Check interests
            interests = user_choices.get("interests", [])
            for interest in interests:
                if any(keyword in interest.lower() for keyword in field_data["keywords"]):
                    score += 3
            
            # Check skills
            skills = user_choices.get("skills", [])
            for skill in skills:
                if any(keyword in skill.lower() for keyword in ["programming", "technical", "coding"]):
                    if field_name in ["Technology", "Engineering"]:
                        score += 2
                elif any(keyword in skill.lower() for keyword in ["creative", "design", "art"]):
                    if field_name in ["Creative Arts"]:
                        score += 2
                elif any(keyword in skill.lower() for keyword in ["communication", "leadership"]):
                    if field_name in ["Business", "Education"]:
                        score += 2
            
            # Check personality
            personality = user_choices.get("personality", "")
            if personality:
                if personality in ["analytical", "technical"] and field_name in ["Technology", "Engineering", "Science & Research"]:
                    score += 2
                elif personality in ["creative", "artistic"] and field_name in ["Creative Arts"]:
                    score += 2
                elif personality in ["social", "helping"] and field_name in ["Healthcare", "Education"]:
                    score += 2
                elif personality in ["leadership", "business"] and field_name in ["Business"]:
                    score += 2
            
            # Check academic performance
            academic = user_choices.get("academic", "")
            if academic == "excellent" and field_name in ["Engineering", "Science & Research", "Healthcare"]:
                score += 1
            elif academic == "good" and field_name in ["Technology", "Business"]:
                score += 1
            else:
                score += 0.5  # Always give some points
            
            field_scores[field_name] = score
        
        # If no fields scored well, pick random ones
        if max(field_scores.values()) < 2:
            top_fields = random.sample(list(self.career_corpus.keys()), min(3, len(self.career_corpus)))
        else:
            # Get top 3 fields
            top_fields = sorted(field_scores.items(), key=lambda x: x[1], reverse=True)[:3]
            top_fields = [field[0] for field in top_fields]
        
        # Prepare recommendations
        recommendations = {}
        for field in top_fields:
            recommendations[field] = self.career_corpus[field]
        
        # Add some random careers as bonus recommendations
        if len(recommendations) < 3:
            bonus_field = random.choice(list(self.career_corpus.keys()))
            if bonus_field not in recommendations:
                recommendations[bonus_field] = self.career_corpus[bonus_field]
        
        return recommendations

def main():
    st.set_page_config(
        page_title="Smart Career Advisor",
        page_icon="🎯",
        layout="wide"
    )
    
    st.title("🎯 Smart Career Counseling System")
    st.markdown("### Get Personalized Career Recommendations - Guaranteed!")
    
    # Initialize expert system
    if 'expert_system' not in st.session_state:
        st.session_state.expert_system = CareerCounselingExpertSystem()
        st.session_state.recommendations_given = False
    
    expert_system = st.session_state.expert_system
    
    # Simple input form - everything is optional but something will always be recommended
    st.sidebar.header("🎓 Tell Me About Yourself")
    
    with st.sidebar:
        st.subheader("Your Interests")
        interests = st.multiselect(
            "What are you interested in?",
            ["Technology & Computers", "Science & Research", "Business & Money", 
             "Arts & Creativity", "Helping People", "Teaching & Education",
             "Engineering & Building", "Healthcare & Medicine", "Sports & Fitness"],
            help="Select any that interest you"
        )
        
        st.subheader("Your Skills")
        skills = st.multiselect(
            "What are you good at?",
            ["Programming & Coding", "Communication", "Creative Thinking", 
             "Problem Solving", "Leadership", "Analytical Thinking",
             "Teamwork", "Writing", "Mathematics"],
            help="Choose your strengths"
        )
        
        st.subheader("Your Personality")
        personality = st.selectbox(
            "Which describes you best?",
            ["", "Analytical & Logical", "Creative & Artistic", "Social & Outgoing", 
             "Leadership & Ambitious", "Practical & Hands-on", "Helping & Caring"],
            help="Pick one that fits you"
        )
        
        st.subheader("Academic Performance")
        academic = st.selectbox(
            "How are your studies?",
            ["", "Excellent", "Good", "Average", "Still figuring out"],
            help="Be honest - this helps us recommend better!"
        )
        
        # Always show the button
        if st.button("🎯 Get Career Recommendations", type="primary", use_container_width=True):
            st.session_state.recommendations_given = True
            st.session_state.user_choices = {
                "interests": interests,
                "skills": skills,
                "personality": personality.lower().split("&")[0].strip() if personality else "",
                "academic": academic.lower() if academic else ""
            }
    
    # Always show recommendations if button was clicked
    if st.session_state.get('recommendations_given', False):
        user_choices = st.session_state.user_choices
        
        with st.spinner("🔍 Analyzing your profile and finding perfect careers..."):
            recommendations = expert_system.generate_recommendations(user_choices)
        
        st.header("🎉 Your Personalized Career Recommendations")
        st.success("Based on your profile, here are careers that could be perfect for you!")
        
        # Display recommendations in columns
        cols = st.columns(len(recommendations))
        
        for idx, (field_name, field_data) in enumerate(recommendations.items()):
            with cols[idx]:
                st.subheader(f"🏆 {field_name}")
                st.markdown(f"**{field_data['description']}**")
                
                st.markdown("**💼 Suggested Careers:**")
                for career in field_data["careers"][:4]:  # Show first 4 careers
                    st.markdown(f"- {career}")
                
                st.markdown(f"**🛠️ Key Skills:** {', '.join(field_data['skills'])}")
                st.markdown(f"**🎓 Education:** {field_data['education']}")
                st.markdown(f"**📈 Outlook:** {field_data['growth']}")
        
        # Why these recommendations?
        st.markdown("---")
        st.header("🤔 Why These Careers Match You")
        
        explanation = "We found these careers based on:\n\n"
        
        if user_choices['interests']:
            explanation += f"- **Your interests:** {', '.join(user_choices['interests'])}\n"
        else:
            explanation += "- **Your open-mindedness** to explore various fields\n"
            
        if user_choices['skills']:
            explanation += f"- **Your skills:** {', '.join(user_choices['skills'])}\n"
        else:
            explanation += "- **Your potential** to develop new skills\n"
            
        if user_choices['personality']:
            explanation += f"- **Your personality:** {user_choices['personality'].title()}\n"
        else:
            explanation += "- **Your adaptable personality** that fits many careers\n"
            
        if user_choices['academic']:
            explanation += f"- **Your academic level:** {user_choices['academic'].title()}\n"
        else:
            explanation += "- **Your learning journey** at any stage\n"
        
        st.markdown(explanation)
        
        # Additional encouragement
        st.markdown("---")
        st.header("🚀 Next Steps")
        st.info("""
        **Remember:** Career choices are personal journeys. These recommendations are starting points!
        - Research more about careers that interest you
        - Talk to professionals in those fields
        - Consider internships or shadowing opportunities
        - Your path may change - that's perfectly normal!
        """)
        
        # Button to try again
        if st.button("🔄 Get Different Recommendations", use_container_width=True):
            st.session_state.recommendations_given = False
            st.rerun()
    
    else:
        # Welcome message when no recommendations yet
        st.markdown("""
        ## 🎯 Welcome to Your Career Advisor!
        
        **How it works:**
        1. **Tell us about yourself** using the sidebar (everything is optional!)
        2. **Click the button** to get personalized career recommendations
        3. **Explore careers** that match your profile
        
        ### 💡 You'll always get recommendations no matter what you choose!
        
        **Even if you:**
        - Don't know your interests yet
        - Are unsure about your skills  
        - Haven't decided on a career path
        - Are just curious about options
        
        *We'll find something interesting for you!*
        """)
        
        # Quick start buttons
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("🎨 I'm Creative", use_container_width=True):
                st.session_state.recommendations_given = True
                st.session_state.user_choices = {
                    "interests": ["Arts & Creativity"],
                    "skills": ["Creative Thinking"],
                    "personality": "creative",
                    "academic": "good"
                }
                st.rerun()
                
        with col2:
            if st.button("💻 I Love Tech", use_container_width=True):
                st.session_state.recommendations_given = True
                st.session_state.user_choices = {
                    "interests": ["Technology & Computers"],
                    "skills": ["Programming & Coding"],
                    "personality": "analytical",
                    "academic": "good"
                }
                st.rerun()
                
        with col3:
            if st.button("🤝 I Like Helping", use_container_width=True):
                st.session_state.recommendations_given = True
                st.session_state.user_choices = {
                    "interests": ["Helping People", "Healthcare & Medicine"],
                    "skills": ["Communication", "Teamwork"],
                    "personality": "helping",
                    "academic": "good"
                }
                st.rerun()

if __name__ == "__main__":
    main()