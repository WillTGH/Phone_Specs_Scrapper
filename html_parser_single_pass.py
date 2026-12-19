from lxml import html
from pathlib import Path
import re

from order_default import ORDER, DEFAULTS

def detailed_level_parsing(html_content, phone_name):
    phone_specs = []

    # clear_output(wait=True) 
    
    # ?phone name
    # print(phone_name)
    phone_specs.append({"phone_name": phone_name})

    index = {}
    for el in html_content.xpath('//*[@data-spec]'):
        index.setdefault((el.tag, el.get("data-spec")), el.text_content())

    for key, tag ,default in ORDER:
        value = index.get((tag, key), DEFAULTS[key])

        # ?special case fields
        if key == "release_date":
            value = [d for d in re.split(r"[.]",value) if d not in ("Released", "")]

        elif key == "body":
            value = [d for d in re.split(r"(?=Folded)", value)
                if d not in ("Folded", "Unfolded", "")]

        elif key == "sim":
            value = [d for d in re.split(r"[·]", value) if d != ""]

        phone_specs.append({key: value})

    return phone_specs

def surface_level_parsing(html_file):
    phone = []
    try:
        with open(html_file, 'r', encoding='utf-8') as f:
            html_content = f.read()

        tree = html.fromstring(html_content)
        # old xpath: '//div[@class="main main-review right l-box col"]'
        spec_list_html = tree.xpath('//div[@id="specs-list"]')[0] if type(tree.xpath('//div[@id="specs-list"]')) == list else tree.xpath('//div[@id="specs-list"]')
        
        phone_name = tree.xpath('//h1[@class="specs-phone-name-title"]')
        phone_name = phone_name[0].text_content() if phone_name else "No phone name found"
        
        return detailed_level_parsing(spec_list_html, phone_name)
    
    except Exception as e:
        # print(f"[ERROR] {html_file}: {e!r}")
        return None