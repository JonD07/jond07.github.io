"""siteGen — assembles the site pages from the core fragment files.

Fragments:
  _header.html   head boilerplate (charset, viewport, stylesheets)
  _sidebar.html  mobile top bar + sidebar panel (opened with <div class="shell">)
  _script.html   page scripts (accordion, drawer, lightbox, active nav)
  _page_N.html   per-page content; the first line names the page,
                 the rest is the main content

Each _page_N.html is written out as <name>.html. Page 0 is the index.
The number of pages is discovered automatically: any _page_N.html that
exists is used, so new pages can be added without touching this script.
"""

import glob
import re


def read_fragment(path):
    with open(path, "r") as f:
        return f.read()


def write_page(name, header, sidebar, script, main):
    title = "Jonathan A. Diller" if name == "index" else f"{name.capitalize()} · Jonathan A. Diller"
    with open(name + ".html", "w") as file:
        # Start file
        file.write("<!DOCTYPE html>\n<html lang=\"en\">\n")

        # Write in the header, with a page-specific title
        file.write("<head>\n")
        file.write(f"\t<title>{title}</title>\n")
        file.write(header)
        file.write("</head>\n")

        # Set up main sections
        file.write("<body>\n")

        # Write sidebar (opens the centered shell column)
        file.write(sidebar)
        file.write("\n")

        # Write main body
        file.write("<main class=\"content\">\n\t<div class=\"content-inner\">\n")
        file.write(main)
        file.write("\t</div>\n</main>\n")

        # End of main section
        file.write("</div>\n")

        # Add scripts
        file.write(script)
        file.write("\n")

        # Footer
        file.write("<footer class=\"foot\">\n")
        file.write("\t&copy; 2026 Jonathan A. Diller &middot; Last updated December 2026\n")
        file.write("</footer>\n")

        # End file
        file.write("</body>\n</html>\n")


# Read in header content
header_content = read_fragment("_header.html")

# Read in sidebar content
bar_content = read_fragment("_sidebar.html")

# Read in script content
script_content = read_fragment("_script.html")

# Start searching for pages...
# Page 0 is the index, all other pages have a name at the top
for page_path in sorted(glob.glob("_page_*.html"), key=lambda p: int(re.search(r"\d+", p).group())):
    with open(page_path, "r") as main_file:
        page = main_file.read()

    # First line names the page; the rest is the main content
    page_name, main_body = page.split("\n", 1)

    # Write page
    write_page(page_name.strip(), header_content, bar_content, script_content, main_body.strip())
