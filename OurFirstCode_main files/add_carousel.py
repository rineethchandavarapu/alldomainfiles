import re

def add_carousel_back():
    file_path = r'c:\Users\klenny\Downloads\all domain files\OurFirstCode_main files\story.html'
    
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    new_hero_html = """
        <!-- Cinematic Hero Carousel -->
        <header class="cinematic-hero">
            <div id="heroCarousel" class="carousel slide hero-carousel-bg" data-bs-ride="carousel" data-bs-interval="4000">
                <div class="carousel-inner" style="height: 100%;">
                    <div class="carousel-item active" style="height: 100%;">
                        <img src="story_herov2_hologram_vision_png_1772859910653.png?v=20260309" class="d-block w-100" style="height: 100%; object-fit: cover; filter: grayscale(100%) brightness(0.25);" alt="Visionary Roadmap">
                    </div>
                    <div class="carousel-item" style="height: 100%;">
                        <img src="story_herov2_global_connect_png_1772859928907.png?v=20260309" class="d-block w-100" style="height: 100%; object-fit: cover; filter: grayscale(100%) brightness(0.25);" alt="Global Connectivity">
                    </div>
                    <div class="carousel-item" style="height: 100%;">
                        <img src="story_hero_journey_path_add_1772856899510.png?v=20260309" class="d-block w-100" style="height: 100%; object-fit: cover; filter: grayscale(100%) brightness(0.25);" alt="Scaling Excellence">
                    </div>
                </div>
            </div>
            <div class="hero-content reveal active">
                <h1 class="hero-title">STORY</h1>
                <p class="hero-subtitle">The journey of building a launchpad for innovation, from a single line of code to a global mission.</p>
            </div>
        </header>
"""
    
    # We need to add the hero-carousel-bg CSS
    new_css = """
        .hero-carousel-bg {
            position: absolute;
            inset: 0;
            z-index: 0;
        }
        .hero-carousel-bg .carousel-item img {
            transform: scale(1.05);
            animation: slowZoom 20s infinite alternate ease-in-out;
        }
"""
    
    # Insert new CSS just before </style>
    content = re.sub(r'</style>', new_css + '\n    </style>', content)

    # Replace the current <header class="cinematic-hero">...</header> with the new one
    content = re.sub(r'<header class="cinematic-hero">.*?</header>', new_hero_html, content, flags=re.DOTALL)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

if __name__ == '__main__':
    add_carousel_back()
    print("Carousel added back successfully")
