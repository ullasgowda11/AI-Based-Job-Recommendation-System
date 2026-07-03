import os
import re

file_path = r"c:\Users\Ullas gowda\Downloads\JRS\Job-Recommendation-System-master\templates\index.html"
with open(file_path, "r", encoding="utf-8") as f:
    html = f.read()

# We need to find the duplicate <section id="form-section" class="container"> and remove it.
# The second one starts right after the first one ends.

# Let's find all occurrences of <section id="form-section"
matches = [m.start() for m in re.finditer(r'<section id="form-section"', html)]

if len(matches) > 1:
    # Remove the second occurrence and everything until the next </section>
    start_remove = matches[1]
    # Find the next </section> after start_remove
    end_remove = html.find('</section>', start_remove) + len('</section>')
    
    html = html[:start_remove] + html[end_remove:]
    
    # Also, we might have an extra </div> from the first block
    # Let's look at the end of the first block before start_remove
    # It should look like:
    # </div>
    #         </div>
    #     </section>
    # If there is an extra </div>, let's fix it by replacing the 3 divs with 2
    html = html.replace('</div>\n</div>\n        </div>\n    </section>', '</div>\n        </div>\n    </section>')
    html = html.replace('</div>\n</div>\n        </div>\n    </section>', '</div>\n        </div>\n    </section>') # Just in case

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(html)
    print("Fixed duplication in index.html!")
else:
    print("No duplication found.")
