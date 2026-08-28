with open(r"c:\Users\klenny\Downloads\all domain files\careers\careers.css", "a", encoding="utf-8") as f:
    f.write("\n/* Aggressive override for default/active state */\n")
    f.write("nav.careers-navbar.navbar .navbar-nav .nav-item .nav-link.active,\n")
    f.write("nav.careers-navbar.navbar .navbar-nav .nav-item .nav-link {\n")
    f.write("    background-color: transparent !important;\n")
    f.write("    background: transparent !important;\n")
    f.write("    border: 1px solid transparent !important;\n")
    f.write("    box-shadow: none !important;\n")
    f.write("    outline: none !important;\n")
    f.write("}\n")
    
    # We want hover to keep the box.
    f.write("nav.careers-navbar.navbar .navbar-nav .nav-item .nav-link:hover {\n")
    f.write("    background-color: rgba(74, 144, 226, 0.1) !important;\n")
    f.write("    background: rgba(74, 144, 226, 0.1) !important;\n")
    f.write("    border: 1px solid rgba(74, 144, 226, 0.3) !important;\n")
    f.write("    border-radius: 6px !important;\n")
    f.write("    box-shadow: 0 0 10px rgba(74, 144, 226, 0.2) !important;\n")
    f.write("}\n")
