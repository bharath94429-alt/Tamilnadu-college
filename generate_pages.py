import re
import os

workspace_dir = "/Users/bharath/Documents/web design"
index_path = os.path.join(workspace_dir, "index.html")

with open(index_path, "r", encoding="utf-8") as f:
    content = f.read()

# Extract segments
# Head and nav stops at the start of Hero Section
head_match = re.search(r'(.*?)(<!-- Hero Section -->)', content, re.DOTALL)
head_nav = head_match.group(1) if head_match else ""

# Footer starts at <!-- Footer -->
footer_match = re.search(r'(<!-- Footer -->.*)', content, re.DOTALL)
footer = footer_match.group(1) if footer_match else ""

# Update links in head_nav and also in index.html later
# Links to update:
# href="#academics" -> href="academics.html"
# href="#admissions" -> href="admissions.html"
# href="#research" -> href="research.html"
# href="#campus" -> href="campus.html"
# href="#alumni" -> href="alumni.html"
# Note: In mobile menu and desktop nav.

link_replacements = {
    'href="#academics"': 'href="academics.html"',
    'href="#admissions"': 'href="admissions.html"',
    'href="#research"': 'href="research.html"',
    'href="#campus"': 'href="campus.html"',
    'href="#alumni"': 'href="alumni.html"',
}

# The Apply Now button in nav might be href="#apply" or href="#admissions"
link_replacements['href="#apply"'] = 'href="apply.html"'

for old, new in link_replacements.items():
    head_nav = head_nav.replace(old, new)
    content = content.replace(old, new)

# And add the index link to the logo
head_nav = head_nav.replace('<div class="flex items-center gap-3 cursor-pointer hover:scale-105 transition-transform origin-left">', 
                            '<a href="index.html" class="flex items-center gap-3 cursor-pointer hover:scale-105 transition-transform origin-left">')
# Close the a tag for the logo inside head_nav
head_nav = head_nav.replace('</span>\n                </div>', '</span>\n                </a>')

# Update index.html with the new links and logo link
content = content.replace('<div class="flex items-center gap-3 cursor-pointer hover:scale-105 transition-transform origin-left">', 
                          '<a href="index.html" class="flex items-center gap-3 cursor-pointer hover:scale-105 transition-transform origin-left">')
content = content.replace('</span>\n                </div>\n                \n                <!-- Desktop Links -->', 
                          '</span>\n                </a>\n                \n                <!-- Desktop Links -->')

with open(index_path, "w", encoding="utf-8") as f:
    f.write(content)

pages = {
    "admissions.html": """
    <!-- Hero Section -->
    <section class="relative min-h-[60vh] flex items-center justify-center pt-24 overflow-hidden rounded-b-[3rem] md:rounded-b-[4rem]">
        <div class="absolute inset-0 z-0">
            <img src="https://images.unsplash.com/photo-1541339907198-e08756dedf3f?auto=format&fit=crop&q=80" alt="Admissions" class="w-full h-full object-cover opacity-80" />
            <div class="absolute inset-0 bg-gradient-to-t from-surface via-surface/80 to-surface/20"></div>
        </div>
        <div class="relative z-10 text-center px-6 reveal">
            <h1 class="font-headline text-5xl md:text-6xl text-primary-container mb-4">Admissions</h1>
            <p class="font-body text-lg text-on-surface-variant max-w-2xl mx-auto">Begin your journey towards engineering excellence and world-class education.</p>
        </div>
    </section>
    
    <section class="py-20 md:py-32 px-6">
        <div class="container mx-auto max-w-5xl">
            <div class="bg-surface-container-low p-8 md:p-12 rounded-3xl shadow-xl reveal">
                <h2 class="font-headline text-3xl mb-6 text-primary-container">Application Process</h2>
                <div class="space-y-8 relative before:absolute before:inset-0 before:ml-5 before:-translate-x-px md:before:mx-auto md:before:translate-x-0 before:h-full before:w-0.5 before:bg-gradient-to-b before:from-transparent before:via-outline-variant before:to-transparent">
                    <div class="relative flex items-center justify-between md:justify-normal md:odd:flex-row-reverse group is-active">
                        <div class="flex items-center justify-center w-10 h-10 rounded-full border-4 border-surface bg-secondary-fixed text-surface font-bold shrink-0 md:order-1 md:group-odd:-translate-x-1/2 md:group-even:translate-x-1/2 shadow md:mx-auto relative z-10">1</div>
                        <div class="w-[calc(100%-4rem)] md:w-[calc(50%-2.5rem)] p-4 rounded-xl border border-outline-variant bg-surface">
                            <h3 class="font-bold text-lg mb-1 text-primary-container">Online Registration</h3>
                            <p class="text-on-surface-variant text-sm">Create an account on our admissions portal and verify your email.</p>
                        </div>
                    </div>
                    <div class="relative flex items-center justify-between md:justify-normal md:odd:flex-row-reverse group is-active">
                        <div class="flex items-center justify-center w-10 h-10 rounded-full border-4 border-surface bg-secondary-fixed text-surface font-bold shrink-0 md:order-1 md:group-odd:-translate-x-1/2 md:group-even:translate-x-1/2 shadow md:mx-auto relative z-10">2</div>
                        <div class="w-[calc(100%-4rem)] md:w-[calc(50%-2.5rem)] p-4 rounded-xl border border-outline-variant bg-surface">
                            <h3 class="font-bold text-lg mb-1 text-primary-container">Submit Documents</h3>
                            <p class="text-on-surface-variant text-sm">Upload transcripts, identity proofs, and standardized test scores.</p>
                        </div>
                    </div>
                    <div class="relative flex items-center justify-between md:justify-normal md:odd:flex-row-reverse group is-active">
                        <div class="flex items-center justify-center w-10 h-10 rounded-full border-4 border-surface bg-secondary-fixed text-surface font-bold shrink-0 md:order-1 md:group-odd:-translate-x-1/2 md:group-even:translate-x-1/2 shadow md:mx-auto relative z-10">3</div>
                        <div class="w-[calc(100%-4rem)] md:w-[calc(50%-2.5rem)] p-4 rounded-xl border border-outline-variant bg-surface">
                            <h3 class="font-bold text-lg mb-1 text-primary-container">Interview</h3>
                            <p class="text-on-surface-variant text-sm">Shortlisted candidates will be invited for a technical and personal interview.</p>
                        </div>
                    </div>
                </div>
                <div class="mt-12 text-center">
                    <a href="apply.html" class="inline-block bg-primary-fixed text-on-primary-fixed px-8 py-3 rounded-full font-bold uppercase tracking-wider text-sm hover:shadow-lg transition-all duration-300">Apply Now</a>
                </div>
            </div>
        </div>
    </section>
    """,
    "academics.html": """
    <!-- Hero Section -->
    <section class="relative min-h-[50vh] flex items-center justify-center pt-24 overflow-hidden rounded-b-[3rem] md:rounded-b-[4rem]">
        <div class="absolute inset-0 z-0">
            <img src="https://images.unsplash.com/photo-1523050854058-8df90110c9f1?auto=format&fit=crop&q=80" alt="Academics" class="w-full h-full object-cover opacity-60" />
            <div class="absolute inset-0 bg-gradient-to-t from-surface via-surface/80 to-surface/20"></div>
        </div>
        <div class="relative z-10 text-center px-6 reveal">
            <h1 class="font-headline text-5xl md:text-6xl text-primary-container mb-4">Academic Programs</h1>
        </div>
    </section>
    
    <section class="py-20 px-6 max-w-6xl mx-auto">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
            <div class="bg-surface-container p-8 rounded-3xl reveal border border-outline-variant/30">
                <span class="material-symbols-outlined text-4xl text-secondary mb-4">computer</span>
                <h3 class="font-headline text-2xl text-primary-container mb-2">Computer Science & Engineering</h3>
                <p class="text-on-surface-variant">Exploring algorithms, artificial intelligence, and scalable software systems.</p>
            </div>
            <div class="bg-surface-container p-8 rounded-3xl reveal border border-outline-variant/30 reveal-delay-100">
                <span class="material-symbols-outlined text-4xl text-secondary mb-4">bolt</span>
                <h3 class="font-headline text-2xl text-primary-container mb-2">Electrical & Electronics</h3>
                <p class="text-on-surface-variant">Focusing on power systems, modern electronics, and sustainable energy.</p>
            </div>
            <div class="bg-surface-container p-8 rounded-3xl reveal border border-outline-variant/30">
                <span class="material-symbols-outlined text-4xl text-secondary mb-4">precision_manufacturing</span>
                <h3 class="font-headline text-2xl text-primary-container mb-2">Mechanical Engineering</h3>
                <p class="text-on-surface-variant">Designing the future through robotics, thermal sciences, and manufacturing.</p>
            </div>
            <div class="bg-surface-container p-8 rounded-3xl reveal border border-outline-variant/30 reveal-delay-100">
                <span class="material-symbols-outlined text-4xl text-secondary mb-4">candlestick_chart</span>
                <h3 class="font-headline text-2xl text-primary-container mb-2">Instrumentation & Control</h3>
                <p class="text-on-surface-variant">Pioneering automation, precision measurement, and advanced control systems.</p>
            </div>
        </div>
    </section>
    """,
    "research.html": """
    <!-- Hero Section -->
    <section class="relative min-h-[50vh] flex items-center justify-center pt-24 overflow-hidden rounded-b-[3rem] md:rounded-b-[4rem]">
        <div class="absolute inset-0 z-0">
            <img src="https://images.unsplash.com/photo-1532094349884-543bc11b234d?auto=format&fit=crop&q=80" alt="Research" class="w-full h-full object-cover opacity-60" />
            <div class="absolute inset-0 bg-gradient-to-t from-surface via-surface/80 to-surface/20"></div>
        </div>
        <div class="relative z-10 text-center px-6 reveal">
            <h1 class="font-headline text-5xl md:text-6xl text-primary-container mb-4">Research & Innovation</h1>
        </div>
    </section>
    
    <section class="py-20 px-6 max-w-[1920px] mx-auto grid grid-cols-1 md:grid-cols-3 gap-8">
        <div class="group relative overflow-hidden rounded-3xl shadow-xl h-96 reveal">
            <img src="https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?auto=format&fit=crop&q=80" class="absolute inset-0 w-full h-full object-cover group-hover:scale-105 transition-transform duration-700">
            <div class="absolute inset-0 bg-gradient-to-t from-black/80 to-transparent"></div>
            <div class="absolute bottom-0 left-0 p-8">
                <h3 class="text-white text-2xl font-bold mb-2">Robotics Lab</h3>
                <p class="text-white/80">Advanced humanoid and industrial robotics research facilities.</p>
            </div>
        </div>
        <div class="group relative overflow-hidden rounded-3xl shadow-xl h-96 reveal reveal-delay-100">
            <img src="https://images.unsplash.com/photo-1517420704952-d9f39740e850?auto=format&fit=crop&q=80" class="absolute inset-0 w-full h-full object-cover group-hover:scale-105 transition-transform duration-700">
            <div class="absolute inset-0 bg-gradient-to-t from-black/80 to-transparent"></div>
            <div class="absolute bottom-0 left-0 p-8">
                <h3 class="text-white text-2xl font-bold mb-2">Data Science Hub</h3>
                <p class="text-white/80">High-performance computing for AI and ML models.</p>
            </div>
        </div>
        <div class="group relative overflow-hidden rounded-3xl shadow-xl h-96 reveal reveal-delay-200">
            <img src="https://images.unsplash.com/photo-1580927752452-89d86da3fa0a?auto=format&fit=crop&q=80" class="absolute inset-0 w-full h-full object-cover group-hover:scale-105 transition-transform duration-700">
            <div class="absolute inset-0 bg-gradient-to-t from-black/80 to-transparent"></div>
            <div class="absolute bottom-0 left-0 p-8">
                <h3 class="text-white text-2xl font-bold mb-2">Nano-Tech Facility</h3>
                <p class="text-white/80">State-of-the-art clean rooms for material science research.</p>
            </div>
        </div>
    </section>
    """,
    "campus.html": """
    <!-- Hero Section -->
    <section class="relative min-h-[60vh] flex items-center justify-center pt-24 overflow-hidden rounded-b-[3rem] md:rounded-b-[4rem]">
        <div class="absolute inset-0 z-0">
            <img src="https://images.unsplash.com/photo-1562774053-701939374585?auto=format&fit=crop&q=80" alt="Campus Life" class="w-full h-full object-cover opacity-70" />
            <div class="absolute inset-0 bg-gradient-to-t from-surface via-surface/80 to-surface/20"></div>
        </div>
        <div class="relative z-10 text-center px-6 reveal">
            <h1 class="font-headline text-5xl md:text-6xl text-primary-container mb-4">Campus Life</h1>
            <p class="font-body text-lg text-on-surface-variant max-w-2xl mx-auto">Discover a vibrant ecosystem designed for growth, creativity, and lifelong memories.</p>
        </div>
    </section>
    
    <section class="py-20 max-w-7xl mx-auto px-6">
        <div class="grid grid-cols-1 md:grid-cols-2 gap-12 items-center">
            <div class="space-y-6 reveal">
                <h2 class="font-headline text-4xl text-primary-container">World-Class Facilities</h2>
                <p class="text-on-surface-variant text-lg leading-relaxed">Our sprawling campus comes equipped with modern hostels, comprehensive sports complexes, and 24/7 library access to ensure every student has the resources they need to thrive both academically and socially.</p>
                <ul class="space-y-3 font-bold text-on-surface">
                    <li>✓ Olympic-sized Swimming Pool</li>
                    <li>✓ Centralized Digital Library</li>
                    <li>✓ Multi-cuisine Cafeterias</li>
                    <li>✓ Modern Hostel Accommodation</li>
                </ul>
            </div>
            <div class="grid grid-cols-2 gap-4 reveal">
                <img src="https://images.unsplash.com/photo-1541339907198-e08756dedf3f?auto=format&fit=crop&q=80" class="rounded-3xl shadow-lg w-full h-48 object-cover">
                <img src="https://images.unsplash.com/photo-1555664424-778a1e5e1b48?auto=format&fit=crop&q=80" class="rounded-3xl shadow-lg w-full h-48 object-cover translate-y-8">
            </div>
        </div>
    </section>
    """,
    "alumni.html": """
    <!-- Hero Section -->
    <section class="relative min-h-[50vh] flex items-center justify-center pt-24 overflow-hidden rounded-b-[3rem] md:rounded-b-[4rem]">
        <div class="absolute inset-0 z-0">
            <img src="https://images.unsplash.com/photo-1523240795612-9a054b0dbfab?auto=format&fit=crop&q=80" alt="Alumni" class="w-full h-full object-cover opacity-60" />
            <div class="absolute inset-0 bg-gradient-to-t from-surface via-surface/80 to-surface/20"></div>
        </div>
        <div class="relative z-10 text-center px-6 reveal">
            <h1 class="font-headline text-5xl md:text-6xl text-primary-container mb-4">Our Alumni Network</h1>
            <p class="font-body text-lg text-on-surface-variant max-w-2xl mx-auto">A global community of leaders, innovators, and pioneers shaping the future.</p>
        </div>
    </section>
    
    <section class="py-20 max-w-4xl mx-auto px-6 text-center">
        <div class="bg-[#001e40] text-white p-12 rounded-[3rem] shadow-2xl reveal">
            <h2 class="font-headline text-4xl mb-6 text-secondary-fixed">Stay Connected</h2>
            <p class="mb-8 text-white/80">Join the official TCE Alumni Directory to mentor students, network with peers, and stay updated on campus news.</p>
            <form class="flex flex-col md:flex-row gap-4 max-w-lg mx-auto">
                <input type="email" placeholder="Your Email Address" class="flex-1 px-6 py-4 rounded-full bg-white/10 border border-white/20 text-white placeholder-white/50 focus:outline-none focus:border-secondary-fixed">
                <button type="button" class="bg-secondary-fixed text-[#001e40] font-bold uppercase tracking-wider px-8 py-4 rounded-full hover:bg-white transition-colors">Join Directory</button>
            </form>
        </div>
    </section>
    """,
    "apply.html": """
    <!-- Hero Section -->
    <section class="relative min-h-[40vh] flex items-center justify-center pt-24 overflow-hidden rounded-b-[3rem] md:rounded-b-[4rem]">
        <div class="absolute inset-0 z-0">
            <div class="absolute inset-0 bg-gradient-to-br from-[#001e40] to-surface"></div>
        </div>
        <div class="relative z-10 text-center px-6 reveal">
            <h1 class="font-headline text-5xl md:text-6xl text-white mb-4">Apply to TCE</h1>
            <p class="font-body text-lg text-white/80 max-w-2xl mx-auto">Fill out the form below to initiate your application for the 26-27 Academic Year.</p>
        </div>
    </section>
    
    <section class="py-20 max-w-3xl mx-auto px-6">
        <form class="space-y-6 bg-surface-container-low p-8 md:p-12 rounded-[2rem] shadow-xl reveal border border-outline-variant/30">
            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
                <div>
                    <label class="block text-sm font-bold text-on-surface mb-2">First Name</label>
                    <input type="text" class="w-full px-4 py-3 rounded-xl border border-outline-variant bg-surface focus:outline-none focus:border-primary-fixed" placeholder="John">
                </div>
                <div>
                    <label class="block text-sm font-bold text-on-surface mb-2">Last Name</label>
                    <input type="text" class="w-full px-4 py-3 rounded-xl border border-outline-variant bg-surface focus:outline-none focus:border-primary-fixed" placeholder="Doe">
                </div>
            </div>
            <div>
                <label class="block text-sm font-bold text-on-surface mb-2">Email Address</label>
                <input type="email" class="w-full px-4 py-3 rounded-xl border border-outline-variant bg-surface focus:outline-none focus:border-primary-fixed" placeholder="john@example.com">
            </div>
            <div>
                <label class="block text-sm font-bold text-on-surface mb-2">Program of Interest</label>
                <select class="w-full px-4 py-3 rounded-xl border border-outline-variant bg-surface focus:outline-none focus:border-primary-fixed">
                    <option>Computer Science & Engineering</option>
                    <option>Electrical & Electronics</option>
                    <option>Mechanical Engineering</option>
                    <option>Instrumentation & Control</option>
                </select>
            </div>
            <button type="button" class="w-full bg-primary-fixed text-on-primary-fixed font-bold uppercase tracking-widest py-4 rounded-xl mt-4 hover:shadow-lg transition-transform hover:-translate-y-1">Submit Application</button>
        </form>
    </section>
    """
}

for page_name, body_content in pages.items():
    page_path = os.path.join(workspace_dir, page_name)
    full_html = head_nav + body_content + footer
    with open(page_path, "w", encoding="utf-8") as f:
        f.write(full_html)

print("Pages generated and index.html updated.")
