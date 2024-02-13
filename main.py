import os
import xml.etree.ElementTree as ET

toc_dict = {}
namespace = {'pmd': 'http://pmd.sourceforge.net/ruleset/2.0.0'}
overrides = []

class Rule:
    def __init__(self, rule) -> None:
        self.name = rule.get('name')

        self.deprecated = rule.get('deprecated') == 'true' if rule.get('deprecated') else False

        if not self.deprecated:
            self.message = rule.get('message')
            
            self.description = rule.find('pmd:description', namespace).text.strip()
            self.priority = rule.find('pmd:priority', namespace).text.strip()
                
            self.example = rule.find('pmd:example', namespace).text.strip()

            self.is_overridden = False
            self.override_priority = self.priority

        self.store_md()

    def store_md(self) -> None:
        markdown_content = f"""# Rule: {self.name}

**Message:** 
{self.message}

**Description:** 
{self.description}

**Priority:** 
{self.priority if not self.is_overridden or self.override_priority == self.priority else f"{self.override_priority} (was {self.priority})"}

**Example:**
```apex
{self.example}
```""" if not self.deprecated else f"""# Rule: {self.name}

This rule is deprecated."""

        # Write markdown content to a file
        output_file = os.path.join(f"{self.name}.md")
        with open(output_file, 'w') as f:
            f.write(markdown_content)
        
    def get_toc_entry(self) -> str:
        if (self.deprecated):
            return  f"|[{self.name}]({self.name})|This rule is deprecated|-|\n"
        return f"|[{self.name}]({self.name})|{self.message}|{self.priority if not self.is_overridden or self.override_priority == self.priority else f"{self.override_priority} (was {self.priority})"}|\n"

def generate_toc():
    toc = "# Table of Contents\n\n"
    for key, values in toc_dict.items():
        if not values:
            continue
        toc += f"# {key[0]}\n\n"
        toc += f"{key[1]}\n\n"
        toc += f"| Rule Name | Message | Priority |\n"
        toc += f"|-|-|-|\n"
        for value in values:
            toc += value.get_toc_entry()
        toc +='\n'
    return toc

def process_xml(xml_file):
    tree = ET.parse(xml_file)
    root = tree.getroot()

    ruleset_name = root.get('name')
    ruleset_description = root.find('.//pmd:description', namespace).text.strip()
    toc_dict[(ruleset_name, ruleset_description)] = []

    for rule_entry in root.findall('.//pmd:rule', namespace):
        r = Rule(rule_entry)
        toc_dict[(ruleset_name, ruleset_description)].append(r)

def process_xml_overrides(xml_file):
    tree = ET.parse(xml_file)
    root = tree.getroot()

    for rule in root.findall('.//pmd:rule', namespace):
        name = rule.get('ref').split('/')[-1]
        priority = rule.find('pmd:priority', namespace)
        if priority is None:
            continue

        priority = priority.text.strip()

        for key, values in toc_dict.items():
            for value in values:
                if name == value.name:
                    value.is_overridden = True
                    value.override_priority = priority
                    value.store_md()

if __name__ == "__main__":
    input_folder = "rulesets"
    override_folder = "override_ruleset"

    for filename in os.listdir(input_folder):
        if filename.endswith(".xml"):
            xml_file = os.path.join(input_folder, filename)
            process_xml(xml_file)


    for filename in os.listdir(override_folder):
        if filename.endswith(".xml"):
            xml_file = os.path.join(override_folder, filename)
            process_xml_overrides(xml_file)
            
    with open('Home.md', 'w') as f:
        f.write(generate_toc())