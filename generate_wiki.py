import os
import xml.etree.ElementTree as ET

toc_dict = {}
namespace = {'pmd': 'http://pmd.sourceforge.net/ruleset/2.0.0'}
overrides = []

class Rule:
    def __init__(self, rule) -> None:
        self.name = rule.get('name')
        self.deprecated = False
        if rule.get('deprecated'):
            self.deprecated = bool(rule.get('deprecated'))

        if not self.deprecated:
            self.message = rule.get('message')
            if self.message == None:
                self.message = 'No message provided'

            self.description = rule.find('pmd:description', namespace)
            if self.description != None:
                self.description = self.description.text.strip()
            else:
                self.description = 'No description provided'
            
            self.priority = rule.find('pmd:priority', namespace)
            if self.priority != None:
                self.priority = self.priority.text.strip()
            else:
                self.priority = 5

            self.example = rule.find('pmd:example', namespace)
            if self.example != None:
                self.example = self.example.text.strip()
            else:
                self.example = '// No example provided'

            self.is_overridden = False
            self.override_priority = self.priority

        self.store_md()

    def get_priority_str(self):
        priority = self.priority
        if self.is_overridden or self.override_priority == self.priority:
            priority = f"{self.override_priority} (was {self.priority})"

        return priority


    def store_md(self) -> None:
        if self.deprecated:
            md_content = (f"# Rule: {self.name}"
                          ""
                          "This rule is deprecated.")
            with open('templates/depricate.md', 'r') as f:
                md_content = f.read().format(self.name)
        else:
            with open('templates/rule.md', 'r') as f:
                md_content = f.read().format(self.name, self.message, self.description, self.get_priority_str(), self.example)

        output_file = os.path.join(f"{self.name}.md")
        with open(output_file, 'w') as f:
            f.write(md_content)
        
    def get_toc_entry(self) -> str:
        if (self.deprecated):
            return  f"|[{self.name}]({self.name})|This rule is deprecated|-|\n"
        
        return f"|[{self.name}]({self.name})|{self.message}|{self.get_priority_str()}|\n"

def generate_toc():
    toc = "# PMD Rules as applied at Arlanis reply\n\n"
    for key, values in toc_dict.items():
        if not values:
            continue
        
        with open('templates/category.md', 'r') as f:
            cat_name = key[0]
            cat_desc = key[1]
            category_toc = f.read().format(cat_name, cat_desc)

        for value in values:
            category_toc += value.get_toc_entry()
        
        category_toc += '\n'
        toc += category_toc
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