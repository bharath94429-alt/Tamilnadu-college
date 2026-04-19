import re
import os

workspace_dir = "/Users/bharath/Documents/web design"
index_path = os.path.join(workspace_dir, "index.html")

with open(index_path, "r", encoding="utf-8") as f:
    index_content = f.read()

# 1. Extract Mobile Nav Buttons Section
mobile_nav_match = re.search(r'(<div class="pt-4 flex items-center justify-between">\s*<button id="search-open-btn-mobile".*?</div>)\s*</div>\s*</div>', index_content, re.DOTALL)
mobile_nav_btn = mobile_nav_match.group(1) if mobile_nav_match else ""

# 2. Extract JS Logic
js_match = re.search(r'(// 5\. Search Modal.*?)\s*\}\);\s*</script>', index_content, re.DOTALL)
js_logic = "\n            " + js_match.group(1) + "\n        });\n    </script>" if js_match else ""

# 3. Extract Modal HTML
modal_match = re.search(r'(<!-- Search Modal -->.*?)</body>', index_content, re.DOTALL)
modal_html = "\n    " + modal_match.group(1).strip() + "\n" if modal_match else ""

files_to_update = ["admissions.html", "academics.html", "research.html", "campus.html", "apply.html", "alumni.html"]

for file in files_to_update:
    path = os.path.join(workspace_dir, file)
    if not os.path.exists(path): continue
    
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Check if already updated
    if 'id="search-open-btn"' in content and 'id="search-modal"' in content:
        print(f"{file} already updated.")
        continue
        
    print(f"Updating {file}...")
    
    # 1. Update Desktop Search Button
    # Replace the generic button
    old_desktop_btn = r'<button class="text-\[#001e40\] hover:text-\[#735c00\] transition-transform hover:scale-110">\s*<span class="material-symbols-outlined" style="font-variation-settings: \'FILL\' 0;">search</span>\s*</button>'
    new_desktop_btn = r'<button id="search-open-btn" class="text-[#001e40] hover:text-[#735c00] transition-transform hover:scale-110" aria-label="Open Search">\n                        <span class="material-symbols-outlined" style="font-variation-settings: \'FILL\' 0;">search</span>\n                    </button>'
    content = re.sub(old_desktop_btn, new_desktop_btn, content)
    
    # 2. Update Mobile Search Button
    # Insert before the end of the mobile menu links
    # Search for: <a href="alumni.html" class="mobile-link text-[#001e40] dark:text-white font-serif text-lg font-medium border-b border-gray-200 dark:border-gray-800 pb-2">Alumni</a>\n                </div>\n            </div>
    if 'id="search-open-btn-mobile"' not in content and mobile_nav_btn:
        old_mobile_end = '<a href="alumni.html"\n                        class="mobile-link text-[#001e40] dark:text-white font-serif text-lg font-medium border-b border-gray-200 dark:border-gray-800 pb-2">Alumni</a>\n                </div>\n            </div>'
        new_mobile_end = '<a href="alumni.html"\n                        class="mobile-link text-[#001e40] dark:text-white font-serif text-lg font-medium border-b border-gray-200 dark:border-gray-800 pb-2">Alumni</a>\n                    ' + mobile_nav_btn + '\n                </div>\n            </div>'
        
        # Try both formats (with or without newline inside tag)
        if old_mobile_end in content:
            content = content.replace(old_mobile_end, new_mobile_end)
        else:
            old_mobile_end2 = '<a href="alumni.html"\n                        class="mobile-link text-[#001e40] dark:text-white font-serif text-lg font-medium border-b border-gray-200 dark:border-gray-800 pb-2">Alumni</a>\n                </div>\n            </div>'
            # regex approach
            content = re.sub(r'(<a href="alumni.html"\s*class="mobile-link[^>]+>Alumni</a>)\s*</div>\s*</div>', r'\1\n                    ' + mobile_nav_btn.replace('\\', '\\\\') + '\n                </div>\n            </div>', content)

    # 3. Add JS Logic and Modal HTML
    if 'id="search-modal"' not in content and js_logic and modal_html:
        # Replace the end of JS block and insert modal before </body>
        # Find: });\n    </script>\n</body>
        content = re.sub(r'\}\);\s*</script>\s*</body>', js_logic + "\n" + modal_html + "</body>", content)
        
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

print("Done!")
