import streamlit as st

# Page configuration
st.set_page_config(
    page_title="⚙️ Mechanical Genius Pro",
    page_icon='⚙️',
    layout='wide',
    initial_sidebar_state="expanded"
)

# Custom CSS with mechanical engineering theme
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Roboto+Mono:wght@400;700&family=Orbitron:wght@500&display=swap');
    
    :root {
        --primary: #2b5876;
        --secondary: #4e4376;
        --accent: #f7971e;
        --dark: #1a2a3a;
        --light: #f8f9fa;
    }
    
    body {
        font-family: 'Roboto Mono', monospace;
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        color: var(--dark);
    }
    
    .hero {
        background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
        color: white;
        padding: 5rem 2rem;
        border-radius: 15px;
        margin-bottom: 3rem;
        text-align: center;
        box-shadow: 0 10px 20px rgba(0,0,0,0.2);
        position: relative;
        overflow: hidden;
    }
    
    .hero h1 {
        font-family: 'Orbitron', sans-serif;
        font-size: 3.5rem;
        margin-bottom: 1rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    
    .hero p {
        font-size: 1.5rem;
        max-width: 800px;
        margin: 0 auto 2rem;
    }
    
    .feature-card {
        background: white;
        border-radius: 15px;
        padding: 2rem;
        margin-bottom: 2rem;
        box-shadow: 0 5px 15px rgba(0,0,0,0.05);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        border-left: 5px solid var(--accent);
        height: 100%;
    }
    
    .feature-card:hover {
        transform: translateY(-10px);
        box-shadow: 0 15px 30px rgba(0,0,0,0.1);
    }
    
    .feature-icon {
        font-size: 3rem;
        color: var(--accent);
        margin-bottom: 1.5rem;
    }
    
    .feature-card h3 {
        color: var(--primary);
        margin-bottom: 1rem;
    }
    
    .cta-button {
        background: linear-gradient(to right, var(--accent), #ff8a00);
        color: white;
        border: none;
        border-radius: 30px;
        padding: 1rem 2rem;
        font-size: 1.2rem;
        font-weight: bold;
        margin: 2rem auto;
        display: block;
        width: fit-content;
        transition: all 0.3s ease;
        box-shadow: 0 5px 15px rgba(247, 151, 30, 0.3);
    }
    
    .cta-button:hover {
        transform: scale(1.05);
        box-shadow: 0 8px 20px rgba(247, 151, 30, 0.4);
    }
    
    .tech-badge {
        background: rgba(0,0,0,0.1);
        border-radius: 20px;
        padding: 0.5rem 1rem;
        margin: 0.3rem;
        display: inline-block;
        font-size: 0.8rem;
    }
    
    /* Animation */
    @keyframes float {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
        100% { transform: translateY(0px); }
    }
    
    .floating {
        animation: float 6s ease-in-out infinite;
    }
    
    /* Dark mode compatibility */
    @media (prefers-color-scheme: dark) {
        body {
            background: linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%);
            color: white;
        }
        
        .feature-card {
            background: rgba(30, 30, 30, 0.9);
            color: white;
        }
        
        .feature-card h3 {
            color: var(--accent);
        }
    }
</style>
""", unsafe_allow_html=True)

# Hero Section
st.markdown("""
<div class="hero">
    <h1>⚙️ MECHANICAL GENIUS PRO</h1>
    <p>Your AI-powered mechanical engineering assistant for design, analysis, and technical documentation</p>
    <div style="font-size: 1.2rem; margin-bottom: 2rem;">
        <span class="tech-badge">CAD Integration</span>
        <span class="tech-badge">2D Drafting</span>
        <span class="tech-badge">3D Modeling</span>
        <span class="tech-badge">Engineering Analysis</span>
    </div>
    <a href="#features" class="cta-button">Explore Features</a>
</div>
""", unsafe_allow_html=True)

# What is Mechanical Genius Pro?
st.markdown("""
## 🤖 What is Mechanical Genius Pro?

Mechanical Genius Pro is an intelligent assistant designed specifically for mechanical engineers, designers, and students. 
It combines **AI-powered guidance** with **powerful engineering tools** to streamline your mechanical design workflow.

Whether you're designing components, creating technical drawings, or performing engineering calculations, 
Mechanical Genius Pro provides the tools and knowledge you need in one integrated platform.
""")

# Features Section
st.markdown("""
<div id="features"></div>
## ✨ Key Features
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📐</div>
        <h3>2D Technical Drafting</h3>
        <ul>
            <li>Create precise engineering drawings</li>
            <li>Standard-compliant dimensioning</li>
            <li>Gear, shaft, and mechanism diagrams</li>
            <li>Export to PNG/DXF formats</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">🛠️</div>
        <h3>3D Parametric Modeling</h3>
        <ul>
            <li>Generate gears, brackets, and more</li>
            <li>Customizable parameters</li>
            <li>Real-time 3D visualization</li>
            <li>STL export for 3D printing</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <div class="feature-icon">📊</div>
        <h3>Engineering Analysis</h3>
        <ul>
            <li>Stress/strain calculations</li>
            <li>Gear force analysis</li>
            <li>Beam bending calculator</li>
            <li>Material selection guide</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

# How It Works
st.markdown("""
## 🚀 How It Works

1. **Describe Your Need**: Tell the AI what mechanical component or analysis you need
2. **Get Smart Suggestions**: Receive parameter recommendations and design guidance
3. **Generate Designs**: Create 2D drawings or 3D models with one click
4. **Analyze & Optimize**: Run engineering calculations on your designs
5. **Export & Share**: Download files for manufacturing or further CAD work
""")

# Call to Action
st.markdown("""
## 🎯 Ready to Boost Your Mechanical Design Workflow?

Get started with Mechanical Genius Pro today and experience the future of mechanical engineering design.
""")

col1, col2, col3 = st.columns([1,2,1])
with col2:
    st.markdown("""
    <a href="/3D_Modeling" class="cta-button floating">Launch Mechanical Genius Pro →</a>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
<small>⚡ Powered by Streamlit | 🏛️ VJCET Mechanical Engineering Department</small>
""", unsafe_allow_html=True)