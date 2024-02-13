import os
import xml.etree.ElementTree as ET

toc_dict = {}

def generate_toc():
    toc = "# Table of Contents\n\n"
    for key, values in toc_dict.items():
        if not values:
            continue
        toc += f"* {key}\n"
        for value in values:
            toc += f"  * {value}\n"
    return toc

def process_xml(xml_file):
    tree = ET.parse(xml_file)
    root = tree.getroot()

    namespace = {'pmd': 'http://pmd.sourceforge.net/ruleset/2.0.0'}
    ruleset_name = root.get('name')
    if not os.path.exists(ruleset_name) and root.findall('.//pmd:rule', namespace):
        os.makedirs(ruleset_name)
    toc_dict[ruleset_name] = []

    for rule in root.findall('.//pmd:rule', namespace):

        rule_name = rule.get('name')

        deprecated = rule.get('deprecated')
        if deprecated and deprecated == 'true':
            markdown_content = f"""# Rule: {rule_name}

This rule is deprecated."""
            continue

        rule_message = rule.get('message')

        rule_description = rule.find('pmd:description', namespace).text.strip()
        print(ruleset_name, rule_name)
        rule_priority = rule.find('pmd:priority', namespace).text.strip()
            
        rule_example = rule.find('pmd:example', namespace).text.strip()

        # Create markdown content
        markdown_content = f"""# Rule: {rule_name}

**Message:** 
{rule_message}

**Description:** 
{rule_description}

**Priority:** 
{rule_priority}

**Example:**
```apex
{rule_example}
```"""

        # Write markdown content to a file
        output_file = os.path.join(f"{ruleset_name}/{rule_name}.md")
        with open(output_file, 'w') as f:
            f.write(markdown_content)

        toc_dict[ruleset_name].append(f"[{rule_name}](<{ruleset_name}/{rule_name}.md>)")

def main():
    input_folder = "rulesets"

    # Iterate through XML files in the input folder
    for filename in os.listdir(input_folder):
        if filename.endswith(".xml"):
            xml_file = os.path.join(input_folder, filename)
            process_xml(xml_file)
            
    with open('Home.md', 'w') as f:
        f.write(generate_toc())

if __name__ == "__main__":
    main()