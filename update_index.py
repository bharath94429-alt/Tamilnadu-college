import re

with open("index.html", "r") as f:
    content = f.read()

# Find the start of the grid
start_str = '<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 md:gap-8">'
end_str = '</div>\n            </div>\n        </section>\n\n        <!-- Campus Life Preview -->'

start_idx = content.find(start_str)
end_idx = content.find(end_str)

if start_idx == -1 or end_idx == -1:
    print("Could not find grid bounds")
else:
    new_grid = """<div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 md:gap-8">
                    <!-- Large Card -->
                    <div
                        class="md:col-span-2 group relative bg-surface-container-low overflow-hidden min-h-[350px] md:min-h-[400px] reveal cursor-pointer shadow-sm hover:shadow-xl transition-shadow duration-500">
                        <img src="dept_cse_1776499814489.png"
                            alt="Computer Science"
                            class="absolute inset-0 w-full h-full object-cover opacity-80 group-hover:scale-105 transition-transform duration-700 ease-out">
                        <div class="absolute inset-0 bg-gradient-to-t from-[#000511] via-[#000511]/60 to-transparent">
                        </div>
                        <div
                            class="absolute bottom-0 left-0 p-8 md:p-10 w-full transform group-hover:-translate-y-2 transition-transform duration-500">
                            <span
                                class="inline-block bg-secondary text-white text-[10px] md:text-xs font-bold uppercase tracking-widest px-3 py-1 mb-4 shadow-sm">Flagship</span>
                            <h3
                                class="font-headline text-2xl md:text-3xl text-white mb-2 group-hover:text-secondary-fixed transition-colors">
                                Computer Science &amp; Engineering</h3>
                            <p
                                class="text-white/80 font-body text-sm max-w-md opacity-90 group-hover:opacity-100 transition-opacity">
                                Leading the frontier in artificial intelligence, cybersecurity, and computational
                                theory.</p>
                        </div>
                    </div>

                    <!-- Vertical Card -->
                    <div
                        class="group relative bg-surface-container-low overflow-hidden min-h-[350px] md:min-h-[400px] p-8 md:p-10 flex flex-col justify-end shadow-sm hover:shadow-xl hover:-translate-y-1 transition-all duration-500 reveal reveal-delay-100 cursor-pointer">
                        <img src="dept_civil_1776499829904.png"
                            alt="Civil Engineering"
                            class="absolute inset-0 w-full h-full object-cover opacity-80 group-hover:scale-105 transition-transform duration-700 ease-out">
                        <div class="absolute inset-0 bg-gradient-to-t from-[#000511] via-[#000511]/40 to-transparent">
                        </div>
                        <div
                            class="relative z-10 w-full transform group-hover:-translate-y-2 transition-transform duration-500">
                            <span
                                class="material-symbols-outlined text-4xl text-secondary-fixed mb-4 group-hover:scale-110 transition-all duration-300 block"
                                style="font-variation-settings: 'FILL' 0;">architecture</span>
                            <h3
                                class="font-headline text-xl md:text-2xl text-white mb-3 group-hover:text-secondary-fixed transition-colors">
                                Civil Engineering</h3>
                            <p
                                class="text-white/80 font-body text-sm opacity-90 group-hover:opacity-100 transition-opacity">
                                Shaping sustainable infrastructure and modern urban environments.</p>
                            <div
                                class="mt-6 w-8 h-px bg-secondary-fixed group-hover:w-full transition-all duration-500 ease-out">
                            </div>
                        </div>
                    </div>

                    <!-- Horizontal Cards Row -->
                    <div
                        class="group relative bg-surface-container-low overflow-hidden p-8 md:p-10 flex flex-col justify-end shadow-sm hover:shadow-lg hover:-translate-y-1 transition-all duration-500 min-h-[280px] md:min-h-[300px] reveal reveal-delay-200 cursor-pointer">
                        <img src="dept_eee_1776499847940.png"
                            alt="Electrical Engineering"
                            class="absolute inset-0 w-full h-full object-cover opacity-80 group-hover:scale-105 transition-transform duration-700 ease-out">
                        <div class="absolute inset-0 bg-gradient-to-t from-[#000511] via-[#000511]/40 to-transparent">
                        </div>
                        <div class="relative z-10">
                            <span
                                class="material-symbols-outlined text-4xl text-secondary-fixed mb-auto group-hover:rotate-12 transition-transform duration-300 block mb-4"
                                style="font-variation-settings: 'FILL' 0;">bolt</span>
                            <h3
                                class="font-headline text-lg md:text-xl text-white mb-2 group-hover:text-secondary-fixed transition-colors">
                                Electrical &amp; Electronics</h3>
                            <p
                                class="text-white/80 font-body text-sm opacity-90 group-hover:opacity-100 transition-opacity">
                                Powering the future through advanced systems design.</p>
                        </div>
                    </div>

                    <div
                        class="group relative bg-surface-container-low overflow-hidden p-8 md:p-10 flex flex-col justify-end shadow-sm hover:shadow-lg hover:-translate-y-1 transition-all duration-500 min-h-[280px] md:min-h-[300px] reveal reveal-delay-300 cursor-pointer">
                        <img src="dept_mech_1776499865171.png"
                            alt="Mechanical Engineering"
                            class="absolute inset-0 w-full h-full object-cover opacity-80 group-hover:scale-105 transition-transform duration-700 ease-out">
                        <div class="absolute inset-0 bg-gradient-to-t from-[#000511] via-[#000511]/40 to-transparent">
                        </div>
                        <div class="relative z-10">
                            <span
                                class="material-symbols-outlined text-4xl text-secondary-fixed mb-auto group-hover:animate-pulse transition-all duration-300 block mb-4"
                                style="font-variation-settings: 'FILL' 0;">precision_manufacturing</span>
                            <h3
                                class="font-headline text-lg md:text-xl text-white mb-2 group-hover:text-secondary-fixed transition-colors">
                                Mechanical Engineering</h3>
                            <p
                                class="text-white/80 font-body text-sm opacity-90 group-hover:opacity-100 transition-opacity">
                                Innovation in robotics, materials, and thermal sciences.</p>
                        </div>
                    </div>

                    <div
                        class="group relative overflow-hidden p-8 md:p-10 flex flex-col justify-end shadow-sm hover:shadow-xl hover:-translate-y-1 transition-all duration-500 min-h-[280px] md:min-h-[300px] reveal reveal-delay-100 cursor-pointer">
                        <img src="dept_ice_1776499957756.png"
                            alt="Instrumentation &amp; Control Engineering"
                            class="absolute inset-0 w-full h-full object-cover opacity-80 group-hover:scale-105 transition-transform duration-700 ease-out">
                        <div class="absolute inset-0 bg-gradient-to-t from-[#000511] via-[#000511]/40 to-transparent">
                        </div>
                        <div class="relative z-10">
                            <span
                                class="material-symbols-outlined text-4xl text-secondary-fixed mb-auto group-hover:scale-110 transition-transform duration-300 block mb-4"
                                style="font-variation-settings: 'FILL' 0;">candlestick_chart</span>
                            <h3
                                class="font-headline text-lg md:text-xl text-white mb-2 group-hover:text-secondary-fixed transition-colors">
                                Instrumentation &amp; Control</h3>
                            <p class="text-white/80 font-body text-sm">Pioneering automation, precision measurement, and
                                advanced systems.</p>
                        </div>
                    </div>

                    <div
                        class="group relative overflow-hidden p-8 md:p-10 flex flex-col justify-end shadow-sm hover:shadow-xl hover:-translate-y-1 transition-all duration-500 min-h-[280px] md:min-h-[300px] reveal reveal-delay-100 cursor-pointer">
                        <img src="dept_it_1776499972658.png"
                            alt="Information Technology"
                            class="absolute inset-0 w-full h-full object-cover opacity-80 group-hover:scale-105 transition-transform duration-700 ease-out">
                        <div class="absolute inset-0 bg-gradient-to-t from-[#000511] via-[#000511]/40 to-transparent">
                        </div>
                        <div class="relative z-10">
                            <span
                                class="material-symbols-outlined text-4xl text-secondary-fixed mb-auto group-hover:scale-110 transition-transform duration-300 block mb-4"
                                style="font-variation-settings: 'FILL' 0;">router</span>
                            <h3
                                class="font-headline text-lg md:text-xl text-white mb-2 group-hover:text-secondary-fixed transition-colors">
                                Information Technology</h3>
                            <p class="text-white/80 font-body text-sm">Leading network systems, web architectures, and cloud solutions.</p>
                        </div>
                    </div>

                    <div
                        class="group relative overflow-hidden p-8 md:p-10 flex flex-col justify-end shadow-sm hover:shadow-xl hover:-translate-y-1 transition-all duration-500 min-h-[280px] md:min-h-[300px] reveal reveal-delay-100 cursor-pointer">
                        <img src="dept_aids_1776499987158.png"
                            alt="AI & Data Science"
                            class="absolute inset-0 w-full h-full object-cover opacity-80 group-hover:scale-105 transition-transform duration-700 ease-out">
                        <div class="absolute inset-0 bg-gradient-to-t from-[#000511] via-[#000511]/40 to-transparent">
                        </div>
                        <div class="relative z-10">
                            <span
                                class="material-symbols-outlined text-4xl text-secondary-fixed mb-auto group-hover:scale-110 transition-transform duration-300 block mb-4"
                                style="font-variation-settings: 'FILL' 0;">psychology</span>
                            <h3
                                class="font-headline text-lg md:text-xl text-white mb-2 group-hover:text-secondary-fixed transition-colors">
                                Artificial Intelligence & Data Science</h3>
                            <p class="text-white/80 font-body text-sm">Driving innovation through machine learning and big data analytics.</p>
                        </div>
                    </div>

                    <div
                        class="group relative overflow-hidden p-8 md:p-10 flex flex-col justify-end shadow-sm hover:shadow-xl hover:-translate-y-1 transition-all duration-500 min-h-[280px] md:min-h-[300px] reveal reveal-delay-100 cursor-pointer">
                        <img src="dept_auto_1776500002545.png"
                            alt="Automobile Engineering"
                            class="absolute inset-0 w-full h-full object-cover opacity-80 group-hover:scale-105 transition-transform duration-700 ease-out">
                        <div class="absolute inset-0 bg-gradient-to-t from-[#000511] via-[#000511]/40 to-transparent">
                        </div>
                        <div class="relative z-10">
                            <span
                                class="material-symbols-outlined text-4xl text-secondary-fixed mb-auto group-hover:scale-110 transition-transform duration-300 block mb-4"
                                style="font-variation-settings: 'FILL' 0;">directions_car</span>
                            <h3
                                class="font-headline text-lg md:text-xl text-white mb-2 group-hover:text-secondary-fixed transition-colors">
                                Automobile Engineering</h3>
                            <p class="text-white/80 font-body text-sm">Designing next-gen automotive platforms and sustainable mobility.</p>
                        </div>
                    </div>

                    <!-- MBA Expanded Card -->
                    <div
                        class="md:col-span-2 group relative overflow-hidden p-8 md:p-10 flex flex-col justify-end shadow-sm hover:shadow-xl hover:-translate-y-1 transition-all duration-500 min-h-[350px] md:min-h-[400px] reveal reveal-delay-100 cursor-pointer">
                        <img src="dept_mba_1776500151242.png"
                            alt="Master of Business Administration"
                            class="absolute inset-0 w-full h-full object-cover opacity-80 group-hover:scale-105 transition-transform duration-700 ease-out">
                        <div class="absolute inset-0 bg-gradient-to-t from-[#000511] via-[#000511]/40 to-transparent">
                        </div>
                        <div class="relative z-10">
                            <span
                                class="material-symbols-outlined text-4xl text-secondary-fixed mb-auto group-hover:scale-110 transition-transform duration-300 block mb-4"
                                style="font-variation-settings: 'FILL' 0;">business_center</span>
                            <h3
                                class="font-headline text-2xl md:text-3xl text-white mb-2 group-hover:text-secondary-fixed transition-colors">
                                Master of Business Administration</h3>
                            <p class="text-white/80 font-body text-sm max-w-lg">Cultivating visionary leaders, strategic management, and global enterprise business acumen.</p>
                        </div>
                    </div>
"""
    new_content = content[:start_idx] + new_grid + content[end_idx:]
    with open("index.html", "w") as f:
        f.write(new_content)
    print("Done writing")

