import streamlit as st
import streamlit.components.v1 as components
import base64
import os

st.set_page_config(page_title="Be My Valentine?", page_icon="💖", layout="wide")

def get_base64_image(image_path):
    try:
        with open(image_path, "rb") as img_file:
            return base64.b64encode(img_file.read()).decode()
    except Exception as e:
        return ""

# Load assets
# Ensure these files exist in the same directory
# Load assets
# Ensure these files exist in the same directory
bear_flower_b64 = get_base64_image("bear_giving_flower.webp")
bear_kiss_b64 = get_base64_image("bear_gives_kiss.webp")
bear_spin_b64 = get_base64_image("bear_spinning_around.webp")

# Load Gallery Images
gallery_images = []
images_dir = "images"
if os.path.exists(images_dir):
    for filename in os.listdir(images_dir):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.webp')):
            img_path = os.path.join(images_dir, filename)
            b64_str = get_base64_image(img_path)
            if b64_str:
                gallery_images.append(b64_str)

# Generate Gallery HTML
gallery_html_items = ""
for i, b64 in enumerate(gallery_images):
    # Determine MIME type based on extension or just default to image/jpeg for simplicity in data URI if it works
    gallery_html_items += f'<div class="polaroid"><img src="data:image/jpeg;base64,{b64}"></div>'




# --- HIDE STREAMLIT CHROME ---
hide_st_style = """
    <style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    .block-container {
        padding-top: 0rem;
        padding-bottom: 0rem;
        padding-left: 0rem;
        padding-right: 0rem;
    }
    /* Hide the scrolling on the main page */
    section.main {
        overflow: hidden; 
    }
    /* Ensure iframe takes full height without scrollbars */
    iframe { 
        height: 100vh !important; 
    }
    </style>
"""
st.markdown(hide_st_style, unsafe_allow_html=True)

# --- CUSTOM HTML/JS ---
html_code = f"""
<!DOCTYPE html>
<html>
<head>
<style>
    @import url('https://fonts.googleapis.com/css2?family=Fredoka+One&family=Varela+Round&display=swap');
    
    body {{
        font-family: 'Varela Round', sans-serif;
        background-color: #fce4ec; /* Light pink background */
        color: #d81b60;
        text-align: center;
        overflow: hidden;
        height: 100vh;
        width: 100vw;
        margin: 0;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        -webkit-user-select: none; /* Safari */     
        -moz-user-select: none; /* Firefox */
        -ms-user-select: none; /* IE10+/Edge */
        user-select: none; /* Standard */
    }}

    h1 {{
        font-family: 'Fredoka One', cursive;
        color: #d81b60;
        font-size: 3rem;
        margin-bottom: 20px;
        z-index: 10;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        padding: 0 10px;
    }}

    .gif-container img {{
        width: 250px;
        border-radius: 15px;
        margin-bottom: 20px;
        z-index: 10;
        filter: drop-shadow(0 4px 6px rgba(0,0,0,0.1));
    }}

    .container {{
        position: relative;
        width: 100%;
        height: 100%;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
    }}

    .buttons {{
        margin-top: 20px;
        display: flex;
        gap: 30px;
        align-items: center;
        justify-content: center;
        width: 100%;
        position: relative;
    }}

    .btn {{
        padding: 15px 32px;
        font-size: 1.5rem;
        border: none;
        border-radius: 50px;
        cursor: pointer;
        font-family: 'Fredoka One', cursive;
        transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }}

    #yesBtn {{
        background-color: #ff4081;
        color: white;
        z-index: 100;
    }}
    
    #yesBtn:hover {{
        background-color: #f50057;
        transform: scale(1.05);
    }}

    #noBtn {{
        background-color: white;
        color: #d81b60;
        z-index: 90;
        position: absolute; /* Allows movement */
        left: 50%; /* Start centered relative to container */
        transform: translateX(80px); /* Offset to the right of Yes button initially */
    }}

    /* Specific modification for initial layout to put buttons side by side properly */
    /* Since noBtn is absolute, we need to manually place it next to Yes button initially */
    .buttons-wrapper {{
        display: flex;
        justify-content: center;
        align-items: center;
        gap: 20px;
        position: relative;
        width: 300px; /* Constrain width */
        height: 100px;
    }}
    
    /* Success Screen */
    #success-container {{
        display: none;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        height: 100vh;
        width: 100vw;
        position: fixed;
        top: 0;
        left: 0;
        background-color: #fce4ec;
        z-index: 200;
        animation: fadeIn 1s ease-in;
    }}
    
    @keyframes fadeIn {{
        from {{ opacity: 0; }}
        to {{ opacity: 1; }}
    }}

    .success-images {{
        display: flex;
        gap: 20px;
        justify-content: center;
        flex-wrap: wrap;
    }}
    
    .success-images img {{
        width: 200px;
        border-radius: 15px;
    }}

    /* Gallery Styling */
    .gallery-container {{
        margin-top: 30px;
        width: 90%;
        display: flex;
        gap: 15px;
        justify-content: center;
        flex-wrap: wrap;
        padding-bottom: 50px;
        max-height: 60vh; /* Allow scrolling within this container if needed */
        overflow-y: auto;
    }}

    .polaroid {{
        background: white;
        padding: 10px 10px 25px 10px; /* Reduced chin */
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
        transform: rotate(-2deg);
        transition: transform 0.3s ease;
        border-radius: 3px;
        width: 150px; 
        height: auto;
        display: flex;
        flex-direction: column;
        align-items: center;
    }}

    .polaroid img {{
        width: 100%;
        height: 150px; /* Square */
        object-fit: cover;
        border-radius: 2px;
        border: 1px solid #f0f0f0;
    }}

    /* Rotate every other one differently for "messy cute" look */
    .polaroid:nth-child(even) {{
        transform: rotate(3deg);
    }}
    .polaroid:nth-child(3n) {{
        transform: rotate(-4deg);
    }}
    .polaroid:nth-child(5n) {{
        transform: rotate(2deg);
    }}
    
    .polaroid:hover {{
        transform: scale(1.1) rotate(0deg);
        z-index: 10;
        box-shadow: 0 10px 20px rgba(0,0,0,0.2);
    }}

    /* Custom Scrollbar for gallery */
    .gallery-container::-webkit-scrollbar {{
        width: 6px;
    }}
    .gallery-container::-webkit-scrollbar-track {{
        background: rgba(255,255,255,0.1); 
        border-radius: 4px;
    }}
    .gallery-container::-webkit-scrollbar-thumb {{
        background: #f48fb1; 
        border-radius: 4px;
    }}

    .sub-text {{
        font-size: 1.5rem;
        margin-top: 15px;
        color: #880e4f;
        font-weight: bold;
    }}
    
    .date-text {{
        font-size: 1.2rem;
        margin-top: 10px;
        color: #ad1457;
    }}

    .header-text {{
        font-family: 'Fredoka One', cursive;
        color: #d81b60;
        font-size: 2.5rem;
        margin-bottom: 5px;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }}

    .sub-header-text {{
        font-family: 'Varela Round', sans-serif;
        color: #e91e63;
        font-size: 1.2rem;
        margin-top: 0;
        margin-bottom: 30px;
    }}

</style>
</head>
<body>

    <div class="container" id="main-container">
        <h1 class="header-text">Happy Four Months Baby!</h1>
        <p class="sub-header-text">Thank you for being the sweetest girlfriend ever</p>

        <div class="gif-container">
            <img src="data:image/webp;base64,{bear_flower_b64}" alt="Bear with Flower">
        </div>
        
        <h1>Will you be my Valentine Sabrina?</h1>
        
        <div class="buttons-wrapper">
             <!-- Yes button is relative flow -->
            <button id="yesBtn" class="btn" onclick="handleYes()">Yes</button>
            <!-- No button starts absolutely positioned relative to wrapper, effectively next to Yes -->
            <button id="noBtn" class="btn">No</button>
        </div>
    </div>

    <div id="success-container">
        <div class="success-images">
            <img src="data:image/webp;base64,{bear_spin_b64}" alt="Excited Bear">
            <img src="data:image/webp;base64,{bear_kiss_b64}" alt="Kissing Bear">
        </div>
        <h1>Yay! You're signed up to be Varun's Valentine! 💖</h1>
        <div class="sub-text">You can't unsubscribe now.</div>
        <div class="date-text">I'll come pick you up at 6 PM on Valentine's Day Princess. 🌹</div>
        
        <div class="gallery-container">
            {gallery_html_items}
        </div>
    </div>

<script>
    const noBtn = document.getElementById("noBtn");
    const yesBtn = document.getElementById("yesBtn");
    const successContainer = document.getElementById("success-container");

    const noTexts = [
        "No", 
        "Are you sure?", 
        "Really sure?", 
        "Really really sure?", 
        "Think about it baby...", 
        "Please Sabrina...", 
        "I'd rather be Stokely's Valentine"
    ];
    
    let textIndex = 0;
    let currentScale = 1;
    let isDodging = false;

    // EVENT LISTENERS
    // For Desktop: Mouseover causes dodge if in dodging phase
    noBtn.addEventListener('mouseover', function(e) {{
        if (isDodging) {{
            moveButton();
        }}
    }});

    // For Mobile: Touchstart causes dodge if in dodging phase
    noBtn.addEventListener('touchstart', function(e) {{
        if (isDodging) {{
            e.preventDefault(); // Stop click
            moveButton();
        }}
    }});
    
    // Click handler for Phase 1 (Text cycle)
    noBtn.addEventListener('click', function(e) {{
        if (isDodging) {{
            e.preventDefault();
            moveButton(); // Extra safety
            return;
        }}

        // Phase 1 Logic
        textIndex++;
        
        if (textIndex < noTexts.length) {{
            // Cycle text
            noBtn.innerText = noTexts[textIndex];
            
            // Grow Yes button
            currentScale += 0.2;
            yesBtn.style.transform = `scale(${{currentScale}})`;
        }}
        
        // If we just hit the last text "Confirm No", next interaction triggers dodge
        if (textIndex === noTexts.length - 1) {{
            // We are now at "Confirm No".
            // The NEXT attempt to interact should trigger dodge mode immediately? 
            // Or should it stay "Confirm No" until they try to click it again?
            // Requirement: "Once the button reads 'Confirm No', the behavior changes. The button enables 'evasive mode'..."
            isDodging = true;
            
            // Note: If the user is currently hovering (desktop), we might want to move immediately
            // But usually they click, mouse is still there. 
            // Let's let them see "Confirm No" for a split second or until they move/click again.
        }}
    }});

    function moveButton() {{
        // Teleport logic
        const viewportWidth = window.innerWidth;
        const viewportHeight = window.innerHeight;
        
        const btnWidth = noBtn.offsetWidth;
        const btnHeight = noBtn.offsetHeight;

        // Calculate random position
        // 50px buffer
        const randomX = Math.random() * (viewportWidth - btnWidth - 100) + 50;
        const randomY = Math.random() * (viewportHeight - btnHeight - 100) + 50;

        // Apply new fixed coordinates attached to body (using fixed positioning for freedom)
        noBtn.style.position = "fixed"; 
        noBtn.style.left = `${{randomX}}px`;
        noBtn.style.top = `${{randomY}}px`;
        noBtn.style.transform = "none"; // Remove initial offset
    }}

    function handleYes() {{
        document.getElementById("main-container").style.display = "none";
        successContainer.style.display = "flex";
        
        // Trigger confetti or something? (Optional polish)
    }}
</script>

</body>
</html>
"""

components.html(html_code, height=0, scrolling=False)
