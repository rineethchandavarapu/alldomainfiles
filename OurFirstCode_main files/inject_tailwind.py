import re
import os

def inject_tailwind():
    base_dir = r'c:\Users\klenny\Downloads\all domain files\OurFirstCode_main files'
    tailwind_file = os.path.join(base_dir, 'stitch_ourfirstcode_corporate_journey', 'our_story_expanded_with_color_photography', 'code.html')
    story_file = os.path.join(base_dir, 'story.html')
    
    with open(tailwind_file, 'r', encoding='utf-8') as f:
        tw_content = f.read()

    with open(story_file, 'r', encoding='utf-8') as f:
        story_content = f.read()

    # 1. Extract Head scripts, fonts, config from Tailwind file
    head_match = re.search(r'<head>(.*?)</head>', tw_content, flags=re.DOTALL | re.IGNORECASE)
    if not head_match:
        print("Could not find <head> in Tailwind file")
        return
    
    tw_head = head_match.group(1)
    
    # We only want the Tailwind CDN, Google Fonts, Tailwind Config, and the custom style block
    tw_scripts = re.findall(r'<script.*?</script>', tw_head, flags=re.DOTALL)
    tw_links = re.findall(r'<link.*?>', tw_head, flags=re.DOTALL)
    tw_styles = re.findall(r'<style>.*?</style>', tw_head, flags=re.DOTALL)

    # Modify the tailwind config to disable preflight
    config_script = ""
    for script in tw_scripts:
        if 'tailwind-config' in script:
            # Insert corePlugins: { preflight: false } before theme:
            script = re.sub(r'theme:\s*\{', 'corePlugins: { preflight: false },\n        theme: {', script)
            config_script = script
            break

    cdn_script = '<script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>'
    
    head_injections = "\n".join([cdn_script, config_script] + tw_links + tw_styles)

    # 2. Extract <main> and trailing <script> from Tailwind file
    main_match = re.search(r'(<main.*?</main>)', tw_content, flags=re.DOTALL | re.IGNORECASE)
    if not main_match:
        print("Could not find <main> in Tailwind file")
        return
    main_html = main_match.group(1)

    # The animations script
    anim_match = re.search(r'<script>\s*// Simple reveal animation.*?((?:.|\n)*?)</script>', tw_content, flags=re.DOTALL | re.IGNORECASE)
    anim_script = f"\n<script>{anim_match.group(1)}</script>\n" if anim_match else ""

    # 3. Replace images in the main_html
    images = re.findall(r'src="(https://lh3\.googleusercontent\.com/[^"]+)"', main_html)
    if len(images) >= 3:
        main_html = main_html.replace(images[0], 'observation_phase_market_charts_png_1772859783401.png?v=20260309')
        main_html = main_html.replace(images[1], 'struggle_coding_story_1772854743008.png?v=20260309')
        main_html = main_html.replace(images[2], 'launch_success_story_1772854762024.png?v=20260309')

    # Also fix potential class conflicts by prefixing some things or ensuring the main wrapper handles it.
    # We will wrap the <main> in <div class="tailwind-wrapper">
    # Wait, if preflight is disabled, background colors might not apply to <body>, so we add bg-surface text-on-surface to main wrapper.
    main_html = f'<div class="bg-surface text-on-surface tailwind-wrapper" style="font-family: \'Inter\', sans-serif;">\n{main_html}\n</div>'

    # 4. Inject into story.html
    # Insert head injections before </head>
    # First, let's remove any previous tailwind configs if they somehow exist
    story_content = re.sub(r'<!-- TAILWIND INJECTION -->.*?<!-- END TAILWIND INJECTION -->', '', story_content, flags=re.DOTALL)
    
    injection_block = f'\n    <!-- TAILWIND INJECTION -->\n    {head_injections}\n    <!-- END TAILWIND INJECTION -->\n</head>'
    story_content = story_content.replace('</head>', injection_block)

    # Replace everything between <div class="story-page-content"> and <!-- Footer -->
    replacement_body = f'<div class="story-page-content">\n{main_html}\n        <!-- Footer -->'
    story_content = re.sub(r'<div class="story-page-content">.*?<!-- Footer -->', replacement_body, story_content, flags=re.DOTALL)

    # Add the animation script before </body>
    story_content = story_content.replace('</body>', f'{anim_script}\n</body>')

    with open(story_file, 'w', encoding='utf-8') as f:
        f.write(story_content)

if __name__ == '__main__':
    inject_tailwind()
    print("Injected Tailwind layout successfully")
